"""Runtime dependencies around the package: the locked Tesseract build with its
licenses, and the Media Feature Pack that OpenCV needs on Windows N/KN."""
import hashlib
from pathlib import Path

import pytest

import media_features
import ocr_bundle

RELEASE = Path(__file__).resolve().parents[1] / 'release'


def test_every_locked_package_ships_its_license_text():
    lock = ocr_bundle.load_lock(RELEASE / 'tesseract-lock.json')
    packages = {package['id'] for package in lock['packages']}
    assert {row['package'] for row in lock['files']} <= packages
    assert 'tessdata/eng.traineddata' in {row['path'] for row in lock['files']}
    for package in lock['packages']:
        text = (RELEASE / package['licenseFile']).read_bytes()
        assert hashlib.sha256(text).hexdigest() == package['licenseSha256'], package['id']


def bundle(tmp_path, files):
    folder = tmp_path / 'ocr'
    rows = []
    for name, data in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(data)
        rows.append(dict(path=name, package='tesseract', length=len(data), sha256=hashlib.sha256(data).hexdigest()))
    return folder, dict(version='5.4.0.20240606', files=rows)


def test_only_the_locked_tesseract_files_can_be_bundled(tmp_path):
    folder, lock = bundle(tmp_path, {'tesseract.exe': b'MZ', 'tessdata/eng.traineddata': b'eng'})
    ocr_bundle.verify_bundle(folder, lock)
    (folder / 'libold.dll').write_bytes(b'old')
    (folder / 'tesseract.exe').write_bytes(b'MZ2')
    (folder / 'tessdata/eng.traineddata').unlink()
    with pytest.raises(ValueError) as raised:
        ocr_bundle.verify_bundle(folder, lock)
    message = str(raised.value)
    assert 'missing: tessdata/eng.traineddata' in message
    assert 'unexpected: libold.dll' in message and 'changed: tesseract.exe' in message


def test_license_texts_are_copied_only_when_they_match_the_lock(tmp_path):
    release = tmp_path / 'release'
    (release / 'tesseract-licenses').mkdir(parents=True)
    (release / 'tesseract-licenses/zlib.txt').write_text('zlib license', encoding='utf-8')
    lock = dict(version='1', files=[], packages=[dict(id='zlib', licenseFile='tesseract-licenses/zlib.txt',
                licenseSha256=hashlib.sha256(b'zlib license').hexdigest())])
    ocr_bundle.copy_licenses(lock, release, tmp_path / 'THIRD_PARTY/tesseract')
    assert (tmp_path / 'THIRD_PARTY/tesseract/licenses/zlib.txt').read_text(encoding='utf-8') == 'zlib license'
    assert (tmp_path / 'THIRD_PARTY/tesseract/tesseract-lock.json').is_file()
    (release / 'tesseract-licenses/zlib.txt').write_text('edited', encoding='utf-8')
    with pytest.raises(ValueError):
        ocr_bundle.copy_licenses(lock, release, tmp_path / 'again')


def fail(error):
    def call():
        raise error
    return call


@pytest.mark.skipif(media_features.os.name != 'nt', reason='Media Foundation exists only on Windows')
def test_windows_without_media_features_is_told_apart_from_a_broken_opencv():
    assert media_features.opencv_unavailable(import_opencv=lambda: None) is None
    missing = fail(OSError('mfplat.dll not found'))
    assert media_features.opencv_unavailable(import_opencv=fail(ImportError('DLL load failed')),
                                             load_media=missing) == 'media_features'
    assert media_features.opencv_unavailable(import_opencv=fail(ImportError('DLL load failed')),
                                             load_media=lambda: None) == 'opencv'


def test_media_feature_guidance_follows_the_saved_language():
    for language in ('简体中文', '繁體中文', 'English', '日本語', '한국어'):
        assert 'Media Feature Pack' in media_features.missing_media_message(language)
    assert media_features.missing_media_message('unknown') == media_features.MESSAGES['简体中文']
