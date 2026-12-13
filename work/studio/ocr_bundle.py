"""Bundle exactly the locked Tesseract build and its third-party license texts.

``release/tesseract-lock.json`` lists every bundled file (tesseract.exe, the DLLs
it imports and eng.traineddata) with its length and SHA-256, and every upstream
package with its license text under ``release/tesseract-licenses``.
"""
import hashlib
import json
import shutil
from pathlib import Path


def load_lock(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def verify_bundle(folder, lock):
    """Raise ValueError unless ``folder`` holds exactly the locked Tesseract files."""
    folder = Path(folder)
    expected = {row['path']: row for row in lock['files']}
    present = {path.relative_to(folder).as_posix() for path in folder.rglob('*') if path.is_file()}
    missing = sorted(set(expected) - present)
    unexpected = sorted(present - set(expected))
    changed = sorted(name for name in set(expected) & present
                     if (folder / name).stat().st_size != expected[name]['length']
                     or _sha256(folder / name) != expected[name]['sha256'])
    problems = [f'{label}: {", ".join(names)}' for label, names in
                (('missing', missing), ('unexpected', unexpected), ('changed', changed)) if names]
    if problems:
        raise ValueError(f'Tesseract files differ from release/tesseract-lock.json ({lock["version"]}): ' + '; '.join(problems))


def copy_licenses(lock, release_folder, target):
    """Copy each package's license text after checking its hash, plus the lock as the version inventory."""
    release_folder, target = Path(release_folder), Path(target)
    (target / 'licenses').mkdir(parents=True, exist_ok=True)
    for package in lock['packages']:
        source = release_folder / package['licenseFile']
        if not source.is_file() or _sha256(source) != package['licenseSha256']:
            raise ValueError(f'License text for {package["id"]} is missing or differs from the lock: {source}')
        shutil.copyfile(source, target / 'licenses' / f'{package["id"]}.txt')
    (target / 'tesseract-lock.json').write_text(json.dumps(lock, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
