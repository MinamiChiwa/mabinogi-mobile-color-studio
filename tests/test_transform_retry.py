"""Precise search survives a Transform snapshot that moved mid-read: the read is retried, input never is."""
import pytest

from native_live import read_toucharea_geometry as geometry
from native_live.read_native_transform import TransformChanged

ARGS = dict(gameassembly_sha256='a', metadata_sha256='b', unityplayer_sha256='c')


def patched(monkeypatch, outcomes):
    """Replace the single observation with scripted outcomes; record attempts and pauses."""
    calls, pauses = [], []

    def once(reader, slot_address, **kwargs):
        calls.append((reader, slot_address, kwargs))
        outcome = outcomes[len(calls) - 1]
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    monkeypatch.setattr(geometry, '_read_toucharea_geometry_cache_once', once)
    monkeypatch.setattr(geometry.time, 'sleep', pauses.append)
    return calls, pauses


def test_moved_snapshot_is_read_again_with_the_same_arguments(monkeypatch):
    result = dict(corners='ok')
    calls, pauses = patched(monkeypatch, [TransformChanged('moved'), TransformChanged('moved'), result])
    checks = []
    out = geometry.read_toucharea_geometry_cache('reader', 0x1000, **ARGS, expected_touch_area=0x2000,
                                                 check=lambda: checks.append(1), adapter='adapter')
    assert out is result
    assert len(calls) == 3 and all(call == calls[0] for call in calls)
    assert calls[0][2]['expected_touch_area'] == 0x2000 and calls[0][2]['adapter'] == 'adapter'
    assert pauses == pytest.approx([0.04, 0.08])
    # The caller's deadline/stop check runs before every attempt and around every pause.
    assert len(checks) == 3 + 2 * 2


def test_snapshot_that_keeps_moving_still_ends_the_read(monkeypatch):
    calls, pauses = patched(monkeypatch, [TransformChanged('moved')] * 3)
    with pytest.raises(TransformChanged):
        geometry.read_toucharea_geometry_cache('reader', 0x1000, **ARGS)
    assert len(calls) == 3 and len(pauses) == 2


def test_other_read_failures_are_not_retried(monkeypatch):
    calls, pauses = patched(monkeypatch, [ValueError('Rect and Transform native object disagree')])
    with pytest.raises(ValueError, match='disagree'):
        geometry.read_toucharea_geometry_cache('reader', 0x1000, **ARGS)
    assert len(calls) == 1 and pauses == []


def test_deadline_or_stop_during_the_wait_ends_the_retry(monkeypatch):
    calls, pauses = patched(monkeypatch, [TransformChanged('moved'), dict(corners='late')])
    seen = []

    def check():
        seen.append(1)
        if len(seen) == 2:  # first check after the failed attempt
            raise TimeoutError('Motion observation deadline expired')

    with pytest.raises(TimeoutError):
        geometry.read_toucharea_geometry_cache('reader', 0x1000, **ARGS, check=check)
    assert len(calls) == 1 and pauses == []


def test_transform_reader_reports_a_moved_hierarchy_as_retryable():
    assert issubclass(TransformChanged, ValueError)
    assert str(TransformChanged('Transform hierarchy changed during observation')) == \
        'Transform hierarchy changed during observation'
