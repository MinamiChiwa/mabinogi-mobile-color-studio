"""Precise search on other setups: a located UnityPlayer, render scaling and input assistants;
screenshot search after the retry wait runs out."""
import hashlib
import os
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from native_input_response import InputGeometry
from native_live.adaptive_build import resolve_unity_layout
from native_live.build_adapters import UNITY_LAYOUT
from native_live.map_unity_window import map_unity_geometry_to_client
from native_live.read_dye_input_backend import InputAssistantActive
from native_live.read_dye_window_mapping import RenderScaleUnavailable, render_scale_viewport
from native_live.service import unavailable_reason
from native_live.unity_layout import UnityEngineUnsupported, locate_unity_layout
from native_status import last_verified_display, result_text
import screenshot_live

LOCAL_UNITYPLAYER = Path(os.environ.get('COLOR_STUDIO_TEST_UNITYPLAYER') or Path(os.environ.get(
    'COLOR_STUDIO_TEST_TW_CLIENT', r'C:\Nexon\Library\MabinogiMobile_TW\appdata')) / 'UnityPlayer.dll')
# Reference answers for the locator: (mouse getter, Screen global, viewport offset) by UnityPlayer.dll SHA-256.
# 2021.3.51 is the registered layout reviewed by hand. 2022.3.76 (TW from 2026-12-16) has no hand-reviewed
# answer; it records what the locator found when a live precise search passed, where the runtime checks each
# item (the Screen object's window handle is the game window, the mouse getter cached by GameAssembly is the
# located entry, the viewport reproduces the measured render size) and refuses the search on any mismatch.
UNITY_LOCATOR_ANSWERS = {
    UNITY_LAYOUT.sha256: (UNITY_LAYOUT.mouse_getter_rva, UNITY_LAYOUT.screen_global_rva, UNITY_LAYOUT.viewport_offset),
    'c43a8be2d125ed0981e964d912c7bd31dc628630df2185a073bf695ffea7e14a': (0x22ed80, 0x1d78e10, 0x124),
}


@pytest.mark.skipif(not LOCAL_UNITYPLAYER.is_file(), reason='local UnityPlayer.dll unavailable')
def test_known_unityplayer_locates_its_recorded_offsets():
    digest = hashlib.sha256(LOCAL_UNITYPLAYER.read_bytes()).hexdigest()
    if digest not in UNITY_LOCATOR_ANSWERS:
        pytest.skip('local UnityPlayer.dll has no recorded answer')
    located = locate_unity_layout(LOCAL_UNITYPLAYER, digest)
    assert (located.mouse_getter_rva, located.screen_global_rva,
            located.viewport_offset) == UNITY_LOCATOR_ANSWERS[digest]
    assert located.located and located.mouse_cache_rva is None


def test_an_unlocatable_unity_engine_names_its_cause():
    with pytest.raises(UnityEngineUnsupported) as raised:
        resolve_unity_layout({}, dict(unityplayer='0' * 64))
    assert unavailable_reason(raised.value) == 'unity_engine'
    assert result_text(dict(stop_reason='unavailable', unavailable_reason='unity_engine'))[0] == '游戏引擎已更新'


def test_render_scale_and_input_assistant_name_their_causes():
    assert unavailable_reason(RenderScaleUnavailable('viewport does not map it')) == 'render_scale'
    assert unavailable_reason(InputAssistantActive('SomeAssistant')) == 'input_assistant'
    assert result_text(dict(stop_reason='observation_failed', stop_detail='render_scale'))[0] == '画面分辨率无法对应'
    assert result_text(dict(stop_reason='unavailable', unavailable_reason='input_assistant'))[0] == '游戏输入被辅助功能接管'


WINDOW = dict(source='win32_client_physical', physical_coordinates=True, minimized=False, visible=True,
              client_size_physical=[1920, 1080], client_origin_physical=[100, 50])
SCREEN = dict(source='current_build_native_screen_fields', size=[1280, 720])


def mapping(origin, scale):
    target = [1920, 1080]
    return dict(source='win32_target_awareness_pixel_lattice',
                coordinate_validation=dict(verified=True,
                    scheme='physical_to_logical_for_hwnd_then_target_context_screen_to_client'),
                physical_client_size=target, native_screen_size=[1280, 720], target_client_size=target,
                target_client_x_by_physical_x=list(range(1920)), target_client_y_by_physical_y=list(range(1080)),
                viewport_origin=origin, viewport_scale=scale, render_scale_verified=True)


def test_viewport_must_reproduce_the_unity_render_size():
    assert render_scale_viewport([1920, 1080], [1280, 720], [0, 0], [2 / 3, 2 / 3]) is not None
    # A 4:3 render inside a 16:9 client leaves 240-pixel bars on both sides.
    assert render_scale_viewport([1920, 1080], [1024, 768], [240, 0], [1024 / 1440, 768 / 1080]) is not None
    assert render_scale_viewport([1920, 1080], [1280, 720], [0, 0], [1., 1.]) is None
    assert render_scale_viewport([1920, 1080], [1280, 720], None, None) is None


def test_board_and_mouse_use_the_same_viewport():
    geometry = dict(screen_origin='unity_bottom_left', axis_aligned_candidate=True,
                    predicted_unity_corners=[[400, 200], [600, 200], [400, 400], [600, 400]])
    mapped = map_unity_geometry_to_client(geometry, WINDOW, SCREEN, pixel_mapping=mapping([0, 0], [2 / 3, 2 / 3]))
    np.testing.assert_allclose(mapped['client_board_candidate'], [600, 480, 900, 780])
    board = InputGeometry(mapped['client_board_candidate'], (500., 500.), 'windows_legacy_mouse_pixels',
                          mapped['pixel_mapping'])
    # The board corner maps back through floor((client - origin) * scale) to Unity
    # pixels 400, 320; vertically the getter's H-y-1 convention is one pixel lower.
    np.testing.assert_allclose(board.local((600, 480)), [-250., 247.5])
    with pytest.raises(ValueError):
        map_unity_geometry_to_client(geometry, WINDOW, SCREEN, pixel_mapping=mapping([0, 0], [1., 1.]))


class Owner:
    def __init__(self):
        self.events = []

    def event(self, kind, **data):
        self.events.append((kind, data))


def test_round_reading_is_shown_as_last_measurement_when_the_retry_wait_ends():
    rules = [dict(enabled=True, exact=True, colors=['#112233'], tolerance=0),
             dict(enabled=True, exact=False, colors=['#445566'], tolerance=5)]
    round_result = dict(verified=True, accepted=True, actual_colors=['#112233', '#445567'], actual_deltas=[0., .4])
    for reason in ('time_used', 'palette_ended'):
        owner, written = Owner(), {}
        # While waiting for a retry the round's reading is no longer current.
        c = SimpleNamespace(current=None, best=None, wait_reading=round_result, rules=rules, actions=[], observations=[],
                            owner=owner, budget=SimpleNamespace(remaining=lambda: 0.),
                            write=lambda name, data: written.update({name: data}))
        final = screenshot_live._publish(c, reason)
        assert (final['verified'], final['stop_reason']) == (False, reason)
        assert [kind for kind, _ in owner.events] == ['screenshot_result'] and written['result.json'] is final
        shown = last_verified_display(final)
        assert shown['label'] == '上次实测（当前未确认）' and shown['colors'] == ['#112233', '#445567']
