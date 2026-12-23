"""Precise search on other computers: swatch verification of misread HEX text and named failure causes."""
from unittest import mock

import numpy as np

from native_live import same_session_dye_planner as planner
from native_live.frame_verification import classify, independently_verified
from native_live.project_probe_io import card_swatch, merge_native_hex
from native_live.service import baseline_failure, unavailable_reason
from native_status import result_text

EXPECTED = ['#112233', '#445566', '#778899']
CARDS = [(10, 10, 60, 60), (110, 10, 60, 60), (210, 10, 60, 60)]


def frame(hexes, reads=()):
    rows = [dict(region=i + 1, ocr_calls=1, ocr_timeouts=0, ocr_empty=0, best_text=None, best_swatch_distance=None)
            for i in range(3)]
    for region, values in reads:
        rows[region - 1].update(values)
    return dict(hex=list(hexes), screenshot_hex=list(hexes), hex_read_diagnostics=rows)


def merged(texts, swatches):
    image = np.zeros((90, 290, 3), np.uint8)
    for (x, y, w, h), color in zip(CARDS, swatches):
        image[y:y + h, x:x + w] = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    decoded = frame(texts, [(2, dict(best_text='#4F5566', best_swatch_distance=10.0))])
    decoded.update(cards=list(CARDS))
    return merge_native_hex(decoded, EXPECTED, [card_swatch(image, card) for card in CARDS])


def test_misread_card_passes_by_swatch_when_another_card_text_matches():
    result = merged(['#112233', None, '#778899'], EXPECTED)
    assert result['hex_source'] == ['screenshot', 'swatch', 'screenshot']
    # A swatch confirms the game HEX but never becomes screenshot text.
    assert result['screenshot_hex'] == ['#112233', None, '#778899']
    assert independently_verified(result, EXPECTED)
    card = classify([result, result], EXPECTED)['cards'][1]
    assert (card['status'], card['verified_by'], card['game_swatch_distance']) == ('verified', 'swatch', 0.0)


def test_swatch_differing_from_game_hex_stays_a_swatch_mismatch():
    result = merged(['#112233', None, '#778899'], ['#112233', '#4F5566', '#778899'])
    assert result['hex_source'][1] == 'native_checkpoint'
    assert not independently_verified(result, EXPECTED)
    assert classify([result, result], EXPECTED)['code'] == 'swatch_mismatch.2'


def test_swatch_alone_on_every_card_is_not_enough():
    result = merged([None, None, None], EXPECTED)
    assert result['hex_source'] == ['native_checkpoint'] * 3
    assert not independently_verified(result, EXPECTED)


def feedback(frames):
    """Visual confirmation of a later readback; the native colors already match."""
    native = dict(stop_reason='target_observed', observed_target_accepted=True, screenshot_verified=False)
    rules = [dict(enabled=True, exact=True, colors=[color], tolerance=0) for color in EXPECTED]
    with mock.patch.object(planner, 'assess_native_feedback', return_value=native):
        return planner.assess_feedback(None, dict(client_hex=EXPECTED), frames, rules)


def test_later_readback_confirms_a_swatch_verified_card():
    frames = [dict(merged(['#112233', None, '#778899'], EXPECTED), captured_monotonic=when) for when in (1., 2.)]
    assert all(planner.screenshot_confirmed(dict(client_hex=EXPECTED), item) for item in frames)
    result = feedback(frames)
    assert (result['screenshot_verified'], result['observed_target_accepted']) == (True, True)


def test_later_readback_by_swatch_alone_is_unconfirmed():
    swatch_only = dict(hex=list(EXPECTED), screenshot_hex=[None] * 3, hex_source=['swatch'] * 3,
                       hex_swatch_distances=[0.] * 3, screenshot_hex_verified=True)
    frames = [dict(swatch_only, captured_monotonic=when) for when in (1., 2.)]
    assert not planner.screenshot_confirmed(dict(client_hex=EXPECTED), frames[0])
    result = feedback(frames)
    assert (result['screenshot_verified'], result['stop_reason']) == (False, 'target_visual_unconfirmed')


def test_each_verification_failure_names_its_cause_and_single_card():
    timeout = frame(['#112233', None, '#778899'], [(2, dict(ocr_timeouts=2))])
    assert classify([timeout, timeout], EXPECTED)['code'] == 'ocr_timeout.2'
    assert classify([frame(['#112234', '#445566', '#778899'])], EXPECTED)['code'] == 'hex_mismatch.1'
    swatch = frame(['#112233', '#445566', None], [(3, dict(best_text='#778899', best_swatch_distance=9.5))])
    verdict = classify([swatch], EXPECTED)
    assert verdict['code'] == 'swatch_mismatch.3' and verdict['cards'][2]['best_swatch_distance'] == 9.5
    assert classify([frame([None, None, '#778899'])], EXPECTED)['code'] == 'ocr_unread'


def test_a_covering_window_and_missing_layout_take_precedence():
    timeout = frame(['#112233', None, '#778899'], [(2, dict(ocr_timeouts=1))])
    covered = classify([timeout], EXPECTED, occluders=[dict(rect=[0, 0, 10, 10], overlap=[0, 0, 5, 5], process='x.exe')])
    assert (covered['reason'], covered['code']) == ('occluded', 'occluded')
    assert classify(None, EXPECTED)['code'] == 'layout'


def test_results_name_the_verification_cause_and_keep_the_layout_text():
    covered = result_text(dict(stop_reason='initial_visual_timeout', stop_detail='occluded'))
    assert covered[0] == '色卡被其他窗口挡住'
    assert result_text(dict(stop_reason='observation_failed', stop_detail='hex_mismatch.2'))[0] == '色码核对不一致'
    layout = result_text(dict(stop_reason='initial_visual_timeout', stop_detail='layout'))
    assert layout == result_text(dict(stop_reason='initial_visual_timeout'))


def test_session_checks_and_repeated_read_failures_name_their_cause():
    assert unavailable_reason(ValueError('Window/Unity screen context changed')) == 'window_context'
    assert unavailable_reason(ValueError('Input backend branch differs')) == 'input_backend'
    assert unavailable_reason(ValueError('Process identity changed')) == 'process_changed'
    for message in ('Invalid hierarchy capacity: -5', 'Hierarchy data/index backlink mismatch', 'Board candidate lies outside client extent'):
        assert unavailable_reason(ValueError(message)) == 'palette_position'
    assert unavailable_reason(ValueError('Short process read')) == 'preparation'
    assert result_text(dict(stop_reason='read_failure_limit', unavailable_reason='palette_position'))[0] == '未能读取色板位置'
    error, reason = baseline_failure(dict(stop_reason='read_failure_limit', errors=[
        dict(type='OSError', message='first'), dict(type='ValueError', message='Window/Unity screen context changed')]))
    assert (error, reason) == ('ValueError: Window/Unity screen context changed', 'window_context')
    shown = result_text(dict(stop_reason='read_failure_limit', unavailable_reason=reason))
    assert shown[0] == '未能核对游戏窗口'
    assert result_text(dict(stop_reason='read_failure_limit'))[0] == '游戏数据连续读取失败'
