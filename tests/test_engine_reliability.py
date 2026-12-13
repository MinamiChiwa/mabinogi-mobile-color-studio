"""OCR start-up on other computers, the planning cache budget and process-handle release."""
import subprocess

import numpy as np
import pytest

import vision
import native_periodic_search as search
from native_live import runtime_read
from native_live.service import unavailable_reason


@pytest.fixture
def ocr_state(monkeypatch, tmp_path_factory):
    for name in ('OCR_AVAILABLE', 'OCR_CONFIG', 'OCR_CWD', 'OCR_TIMEOUT', 'OCR_TIME_SCALE', 'OCR_WARMUP'):
        monkeypatch.setattr(vision, name, getattr(vision, name))
    monkeypatch.setattr(vision.pytesseract.pytesseract, 'tesseract_cmd', vision.pytesseract.pytesseract.tesseract_cmd)
    monkeypatch.setattr(vision.shutil, 'which', lambda name: None)
    # A local package build leaves the bundled OCR in work/studio/bundle/ocr, which
    # configure_ocr prefers; point the program root at an empty folder so the tests
    # only see the installation they create.
    monkeypatch.setattr(vision.sys, '_MEIPASS', str(tmp_path_factory.mktemp('program-root')), raising=False)


def installation(root):
    (root / 'tessdata').mkdir(parents=True)
    (root / 'tesseract.exe').write_bytes(b'MZ')
    (root / 'tessdata/eng.traineddata').write_bytes(b'eng')
    return root


def test_ocr_runs_in_its_folder_and_sizes_limits_from_the_warm_up(tmp_path, monkeypatch, ocr_state):
    folder = installation(tmp_path / 'Tesseract-OCR')
    monkeypatch.setenv('TESSERACT_HOME', str(folder))
    calls = []
    ticks, real = [0., 3., 3., 4.2], vision.time.monotonic
    monkeypatch.setattr(vision.time, 'monotonic', lambda: ticks.pop(0) if ticks else real())

    def probe(args, **options):
        calls.append((args, options))
        return subprocess.CompletedProcess(args, 0, b'List of available languages (1):\r\neng\r\n', b'')

    monkeypatch.setattr(vision, '_ocr_probe', probe)
    assert vision.configure_ocr(strict=True)
    # The installation folder is the working directory and tessdata is passed
    # relatively, so the folder path never reaches Tesseract's command line.
    assert calls[0][0] == [str(folder / 'tesseract.exe'), '--list-langs', '--tessdata-dir', 'tessdata']
    assert all(options['cwd'] == str(folder) for _, options in calls)
    assert [args[1:3] for args, _ in calls[1:]] == [['stdin', 'stdout']] * 2
    assert vision.OCR_CONFIG == '--tessdata-dir tessdata' and vision.OCR_CWD == str(folder)
    # A 1.2 s steady call (slow computer) widens both limits within their caps.
    assert vision.OCR_TIMEOUT == pytest.approx(7.2)
    assert vision.OCR_TIME_SCALE == pytest.approx(1.2 / .35)
    assert vision.OCR_WARMUP['cold_seconds'] == 3.


def test_unreadable_folder_path_is_reported_as_its_own_cause(tmp_path, monkeypatch, ocr_state):
    monkeypatch.setenv('TESSERACT_HOME', str(installation(tmp_path / 'Tesseract-OCR')))
    monkeypatch.setattr(vision, '_path_encodable', lambda path: False)
    monkeypatch.setattr(vision, '_ocr_probe', lambda args, **options: subprocess.CompletedProcess(args, 1, b'', b''))
    with pytest.raises(vision.OcrUnavailable) as raised:
        vision.configure_ocr(strict=True)
    assert unavailable_reason(raised.value) == 'ocr.pathUnreadable'
    assert 'D:\\ColorStudio' in str(raised.value)
    assert vision.OCR_AVAILABLE is False


def test_a_component_too_slow_to_answer_is_named_without_a_new_cause(tmp_path, monkeypatch, ocr_state):
    monkeypatch.setenv('TESSERACT_HOME', str(installation(tmp_path / 'Tesseract-OCR')))

    def slow(args, **options):
        raise subprocess.TimeoutExpired(args, options.get('timeout'))

    monkeypatch.setattr(vision, '_ocr_probe', slow)
    with pytest.raises(vision.OcrUnavailable) as raised:
        vision.configure_ocr(strict=True)
    assert raised.value.capability_reason == 'ocr.componentInvalid'
    assert '20 秒' in str(raised.value)


def test_ocr_timeout_is_retried_once_and_counted_apart_from_empty_reads(monkeypatch, ocr_state):
    monkeypatch.setattr(vision, 'OCR_AVAILABLE', True)
    monkeypatch.setattr(vision, 'OCR_TIMEOUT', 2.)

    def delta(before):
        after = vision.ocr_counters()
        return after[0] - before[0], after[2] - before[2]

    allowances = []

    def slow_then_text(image, **options):
        allowances.append(options['timeout'])
        if len(allowances) == 1:
            raise subprocess.TimeoutExpired('tesseract', options['timeout'])
        return '#A1B2C3\n'

    before = vision.ocr_counters()
    monkeypatch.setattr(vision, '_ocr_text', slow_then_text)
    assert vision._tesseract(None, '') == '#A1B2C3'
    assert allowances == [2., 4.] and delta(before) == (1, 0)

    def always_slow(image, **options):
        raise subprocess.TimeoutExpired('tesseract', options['timeout'])

    before = vision.ocr_counters()
    monkeypatch.setattr(vision, '_ocr_text', always_slow)
    assert vision._tesseract(None, '') == '' and delta(before) == (2, 0)
    before = vision.ocr_counters()
    monkeypatch.setattr(vision, '_ocr_text', lambda image, **options: '  ')
    assert vision._tesseract(None, '') == '' and delta(before) == (0, 1)


def session():
    pixels = np.arange(4 * 4 * 3, dtype=np.uint8).reshape(4, 4, 3)
    return dict(pixels=(pixels,), color_preserve_ratio=.25)


def test_oversized_preprocessing_is_used_without_being_retained(monkeypatch):
    baseline = search.periodic_samples(session(), 0, 0., 0.)
    small = session()
    monkeypatch.setattr(search, 'PREPROCESS_CACHE_BYTES', sum(value.nbytes for value in baseline) - 1)
    result = search.periodic_samples(small, 0, 0., 0.)
    assert len(small['_periodic_sample_cache']) == 0
    for expected, actual in zip(baseline, result):
        np.testing.assert_array_equal(actual, expected)
        assert not actual.flags.writeable


def test_cache_budget_evicts_the_oldest_entry_without_changing_values(monkeypatch):
    cached = session()
    first = search.periodic_samples(cached, 0, 0., 0.)
    monkeypatch.setattr(search, 'PREPROCESS_CACHE_BYTES', sum(value.nbytes for value in first) * 2)
    assert search.periodic_samples(cached, 0, 0., 0.) is first
    search.periodic_samples(cached, 0, .25, 0.)
    search.periodic_samples(cached, 0, .5, 0.)
    assert len(cached['_periodic_sample_cache']) == 2
    reloaded = search.periodic_samples(cached, 0, 0., 0.)
    assert reloaded is not first
    for expected, actual in zip(first, reloaded):
        np.testing.assert_array_equal(actual, expected)


class Kernel:
    def __init__(self):
        self.closed = []

    def OpenProcess(self, access, inherit, pid):
        return 4321

    def CloseHandle(self, handle):
        self.closed.append(handle)
        return 1


class Modules:
    def __init__(self, listed):
        self.listed = listed

    def EnumProcessModulesEx(self, *args):
        return self.listed

    def GetModuleFileNameExW(self, *args):
        return 0


@pytest.mark.parametrize('listed', [0, 1], ids=['listing_failed', 'game_assembly_not_loaded'])
def test_process_reader_closes_its_handle_when_preparation_fails(monkeypatch, listed):
    kernel = Kernel()
    monkeypatch.setattr(runtime_read, 'K', kernel)
    monkeypatch.setattr(runtime_read, 'P', Modules(listed))
    with pytest.raises((OSError, ValueError)):
        runtime_read.Reader(1000)
    assert kernel.closed == [4321]
