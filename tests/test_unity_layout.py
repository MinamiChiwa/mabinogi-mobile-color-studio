"""UnityPlayer is located only from Unity's own icall implementations; a differing offset disables precise search."""
import hashlib
import os
import struct
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from native_live import adaptive_build, read_dye_motion, unity_layout
from native_live.build_adapters import NATIVE_OFFSETS
from native_live.managed_layout_contract import LAYOUTS

BASE = 0x180000000
TEXT, RDATA, DATA, END = 0x1000, 0x8000, 0xC000, 0x10000
FILLERS = ('UnityEngine.Filler::first', 'UnityEngine.Filler::second')
PLACEMENTS = ('after', 'after_gap', 'before', 'before_gap')
CLIENT = Path(os.environ.get('COLOR_STUDIO_TEST_TW_CLIENT', r'C:\Nexon\Library\MabinogiMobile_TW\appdata'))


def i32(value):
    return struct.pack('<i', value)


class SyntheticPlayer:
    """A flat x64 UnityPlayer: code, read-only data and writable data sections."""

    def __init__(self, *, placement='after', table_section='rdata', screen='inline', offsets=None,
                 screen_global=DATA + 0x800, height_global=None, duplicate_table=False, duplicate_name=False,
                 viewports=(0x124,), scale_gap=0x10):
        self.raw = bytearray(END)
        self.cursor = TEXT
        self.ranges = []
        self.viewports = viewports
        self.offsets = dict(vars(NATIVE_OFFSETS))
        self.offsets.update(offsets or {})
        o = self.offsets
        self.screen_global = screen_global
        accessor = self.emit(lambda at: b'\x48\x8b\x05' + i32(self.screen_global - at - 7) + b'\xc3')
        functions = {name: self.emit(b'\xc3') for name in FILLERS}
        functions[unity_layout.MOUSE] = self.emit(b'\x48\x31\xc0\xc3')
        for name, field, holder in ((unity_layout.SCREEN_WIDTH, o['screen_width'], self.screen_global),
                                    (unity_layout.SCREEN_HEIGHT, o['screen_height'], height_global or self.screen_global)):
            if screen == 'inline':
                functions[name] = self.emit(lambda at, holder=holder, field=field:
                                            b'\x48\x8b\x05' + i32(holder - at - 7) + b'\x8b\x80' + i32(field) + b'\xc3')
            else:
                target = accessor if holder == self.screen_global else self.emit(
                    lambda at, holder=holder: b'\x48\x8b\x05' + i32(holder - at - 7) + b'\xc3')
                functions[name] = self.emit(lambda at, field=field, target=target:
                                            b'\x48\x83\xec\x28\xe8' + i32(target - at - 9) + b'\x8b\x80' + i32(field)
                                            + b'\x48\x83\xc4\x28\xc3')
        for item, name in unity_layout.RECT_VECTORS.items():
            functions[name] = self.emit(b'\x48\x8b\x41\x10\xf2\x0f\x10\x80' + i32(o[item]) + b'\xf2\x0f\x11\x02\xc3')
        functions[unity_layout.RECT] = self.emit(b'\x48\x8b\x59\x10\x80\xbb' + i32(o['rect_refresh']) + b'\x00'
                                                 + b'\x0f\x10\x83' + i32(o['rect']) + b'\x0f\x11\x02\xc3')
        functions[unity_layout.PARENT] = self.emit(b'\x48\x8b\x41\x10\x48\x8b\x80' + i32(o['transform_parent']) + b'\xc3')
        doublings = {48: b'\x48\x01\xd2', 24: b''}[o['trs_stride']]
        functions[unity_layout.LOCAL_POSITION] = self.emit(
            b'\x48\x8b\x99' + i32(o['transform_access']) + b'\x0f\x10\x89' + i32(o['transform_access'])
            + b'\x66\x0f\x6f\xc1\x66\x0f\x73\xd8\x08\x66\x0f\x7e\xc0\x48\x8d\x14\x40\x66\x48\x0f\x7e\xc8'
            + doublings + b'\x48\x8b\x88' + i32(o['hierarchy_local_trs']) + b'\x0f\x10\x14\xd1\xc3')
        for origin in viewports:
            scale = origin + scale_gap
            if screen == 'inline':
                # client = unity / scale + origin; the same register also reads the height and the window handle.
                code = lambda at, origin=origin, scale=scale: (
                    b'\x48\x8b\x0d' + i32(self.screen_global - at - 7) + b'\xf3\x41\x0f\x10\x08'
                    + b'\x66\x0f\x6e\x91' + i32(o['screen_height']) + b'\xf3\x0f\x5e\x89' + i32(scale)
                    + b'\x66\x0f\x6e\x81' + i32(origin) + b'\x0f\x5b\xc0\xf3\x0f\x58\xc8'
                    + b'\x66\x0f\x6e\x81' + i32(origin + 4) + b'\xf3\x0f\x5e\x91' + i32(scale + 4)
                    + b'\x48\x8b\x89' + i32(o['screen_hwnd']) + b'\xc3')
            else:
                code = lambda at, origin=origin, scale=scale: (
                    b'\x48\x83\xec\x28\xe8' + i32(accessor - at - 9) + b'\x4c\x8b\xc0'
                    + b'\xf3\x0f\x5e\x88' + i32(scale) + b'\x66\x0f\x6e\x80' + i32(origin)
                    + b'\x66\x0f\x6e\x80' + i32(origin + 4) + b'\xf3\x0f\x5e\x90' + i32(scale + 4)
                    + b'\x49\x8b\x88' + i32(o['screen_hwnd']) + b'\x48\x83\xc4\x28\xc3')
            start = self.emit(code)
            self.ranges.append((start, self.cursor))
        self.functions = functions

        names = [*FILLERS[:1], *unity_layout.ICALLS, *FILLERS[1:]]
        strings = RDATA + 0x100
        name_pointers = []
        for name in names:
            encoded = name.encode('ascii') + b'\x00'
            self.raw[strings:strings + len(encoded)] = encoded
            name_pointers.append(BASE + strings)
            strings += len(encoded) + 3
        code_pointers = [BASE + functions[name] for name in names]
        count = len(names)
        table = (RDATA + 0x2000) if table_section == 'rdata' else (DATA + 0x100)
        if placement == 'after':
            layout = [(table, name_pointers), (table + 8 * count, code_pointers)]
        elif placement == 'after_gap':
            layout = [(table, name_pointers), (table + 8 * count + 8, code_pointers)]
        elif placement == 'before':
            layout = [(table, code_pointers), (table + 8 * count, name_pointers)]
        else:
            layout = [(table, code_pointers), (table + 8 * count + 8, name_pointers)]
        if duplicate_table:
            names_at = layout[0][0] if placement.startswith('after') else layout[1][0]
            layout.append((names_at - 8 * count if placement.startswith('after') else names_at + 8 * count, code_pointers))
        if duplicate_name:
            layout.append((DATA + 0x900, [name_pointers[names.index(unity_layout.MOUSE)]]))
        for start, values in layout:
            struct.pack_into('<%dQ' % len(values), self.raw, start, *values)

    def emit(self, code):
        at = self.cursor
        data = code(at) if callable(code) else code
        self.raw[at:at + len(data)] = data
        self.cursor = (at + len(data) + 15) & ~15
        return at

    def image(self):
        sections = [unity_layout.Section('.text', TEXT, RDATA - TEXT, TEXT, RDATA - TEXT, 0x60000020),
                    unity_layout.Section('.rdata', RDATA, DATA - RDATA, RDATA, DATA - RDATA, 0x40000040),
                    unity_layout.Section('.data', DATA, END - DATA, DATA, END - DATA, 0xC0000040)]
        return unity_layout.Image(bytes(self.raw), BASE, sections, self.ranges, version=(2099, 1, 2))


class IcallTableTests(unittest.TestCase):
    def test_every_table_placement_in_either_data_section_is_located(self):
        for section in ('rdata', 'data'):
            for placement in PLACEMENTS:
                with self.subTest(section=section, placement=placement):
                    player = SyntheticPlayer(placement=placement, table_section=section)
                    located = unity_layout.locate_in_image(player.image())
                    self.assertEqual(located, (player.functions[unity_layout.MOUSE], player.screen_global, 0x124))

    def test_implementation_tables_on_both_sides_are_ambiguous(self):
        for placement in PLACEMENTS:
            with self.subTest(placement=placement):
                player = SyntheticPlayer(placement=placement, duplicate_table=True)
                with self.assertRaisesRegex(ValueError, 'ambiguous'):
                    unity_layout.locate_in_image(player.image())

    def test_second_name_entry_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'not unique'):
            unity_layout.locate_in_image(SyntheticPlayer(duplicate_name=True).image())


class ScreenGlobalTests(unittest.TestCase):
    def test_accessor_call_form_gives_the_same_global(self):
        player = SyntheticPlayer(screen='accessor')
        self.assertEqual(unity_layout.locate_in_image(player.image())[1], player.screen_global)

    def test_width_and_height_must_share_one_global(self):
        for screen in ('inline', 'accessor'):
            with self.subTest(screen=screen):
                with self.assertRaisesRegex(ValueError, 'different globals'):
                    unity_layout.locate_in_image(SyntheticPlayer(screen=screen, height_global=DATA + 0x808).image())

    def test_global_in_read_only_data_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'writable data'):
            unity_layout.locate_in_image(SyntheticPlayer(screen_global=RDATA + 0x10).image())


class ScreenViewportTests(unittest.TestCase):
    def test_conversion_code_gives_the_viewport_for_both_global_forms(self):
        for screen in ('inline', 'accessor'):
            for origin in (0x120, 0x124):
                with self.subTest(screen=screen, origin=hex(origin)):
                    player = SyntheticPlayer(screen=screen, viewports=(origin, origin))
                    self.assertEqual(unity_layout.locate_in_image(player.image())[2], origin)

    def test_conversions_must_agree(self):
        with self.assertRaisesRegex(ValueError, 'viewport ambiguous'):
            unity_layout.locate_in_image(SyntheticPlayer(viewports=(0x120, 0x124)).image())

    def test_missing_conversion_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'viewport conversion not found'):
            unity_layout.locate_in_image(SyntheticPlayer(viewports=()).image())

    def test_scale_must_follow_the_origin_by_sixteen_bytes(self):
        with self.assertRaisesRegex(ValueError, 'viewport conversion not found'):
            unity_layout.locate_in_image(SyntheticPlayer(scale_gap=0x18).image())


class NativeOffsetTests(unittest.TestCase):
    CHANGES = {
        'screen_width': ('Screen.width', 0x100),
        'screen_height': ('Screen.height', 0x10c),
        'anchor_min': ('anchor_min', 0xc0),
        'anchor_max': ('anchor_max', 0xd8),
        'anchored_position': ('anchored_position', 0xd0),
        'size_delta': ('size_delta', 0xe8),
        'pivot': ('pivot', 0xf0),
        'rect': ('RectTransform.rect', 0xb0),
        'rect_refresh': ('refresh flag', 0xf2),
        'transform_parent': ('Transform.parent', 0x98),
        'transform_access': ('local position getter', 0x40),
        'hierarchy_local_trs': ('local TRS', 0x20),
        'trs_stride': ('stride', 24),
    }

    def test_each_changed_offset_names_the_item(self):
        for field, (item, value) in self.CHANGES.items():
            with self.subTest(field=field):
                with self.assertRaisesRegex(ValueError, item):
                    unity_layout.locate_in_image(SyntheticPlayer(offsets={field: value}).image())

    def test_reviewed_offsets_are_accepted_for_any_engine_version(self):
        player = SyntheticPlayer()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, 'UnityPlayer.dll')
            path.write_bytes(b'stand-in')
            with mock.patch.object(unity_layout.Image, 'from_pe', return_value=player.image()):
                layout = unity_layout.locate_unity_layout(path, 'ab' * 32)
        self.assertTrue(layout.located)
        self.assertEqual(layout.layout_id, 'located-2099.1.2-' + 'ab' * 6)
        self.assertEqual((layout.mouse_getter_rva, layout.screen_global_rva, layout.viewport_offset, layout.mouse_cache_rva),
                         (player.functions[unity_layout.MOUSE], player.screen_global, 0x124, None))

    def test_changed_offset_is_reported_as_engine_update(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, 'UnityPlayer.dll')
            path.write_bytes(b'stand-in')
            image = SyntheticPlayer(offsets=dict(pivot=0xf0)).image()
            with mock.patch.object(unity_layout.Image, 'from_pe', return_value=image):
                with self.assertRaises(unity_layout.UnityEngineUnsupported) as raised:
                    unity_layout.locate_unity_layout(path, 'cd' * 32)
        self.assertEqual(raised.exception.capability_reason, 'unity_engine')
        self.assertIn('pivot', raised.exception.detail)


class ManagedLayoutTests(unittest.TestCase):
    REFERENCE = ('object', [('a', 16, 'int32'), ('b', 24, 'IntPtr')])
    VALUE = ('System.ValueType', [('x', 0, 'float'), ('y', 4, 'float')])

    def test_reference_type_may_gain_fields(self):
        actual = ('object', [('a', 16, 'int32'), ('added', 20, 'int32'), ('b', 24, 'IntPtr'), ('tail', 32, 'bool')])
        self.assertTrue(adaptive_build.layout_compatible(self.REFERENCE, actual))

    def test_reference_type_field_must_keep_offset_type_and_parent(self):
        for actual in (('object', [('a', 16, 'int32'), ('b', 32, 'IntPtr')]),
                       ('object', [('a', 16, 'int64'), ('b', 24, 'IntPtr')]),
                       ('object', [('a', 16, 'int32')]),
                       ('Other.Base', [('a', 16, 'int32'), ('b', 24, 'IntPtr')])):
            with self.subTest(actual=actual):
                self.assertFalse(adaptive_build.layout_compatible(self.REFERENCE, actual))

    def test_value_types_and_interfaces_match_exactly(self):
        self.assertTrue(adaptive_build.layout_compatible(self.VALUE, ('System.ValueType', list(self.VALUE[1]))))
        self.assertFalse(adaptive_build.layout_compatible(
            self.VALUE, ('System.ValueType', [*self.VALUE[1], ('z', 8, 'float')])))
        self.assertFalse(adaptive_build.layout_compatible((None, []), (None, [('x', 0, 'int32')])))

    def test_contract_checks_the_managed_to_native_pointer_the_readers_follow(self):
        self.assertEqual(LAYOUTS['UnityEngine.Object'], ('object', [('m_CachedPtr', NATIVE_OFFSETS.managed_native, 'IntPtr')]))
        self.assertNotIn('UnityEngine.InputSystem.InputManager', LAYOUTS)

    def test_gesture_contract_lists_only_the_fields_the_motion_reader_reads(self):
        # The KR 2026-12 client moved isRightButton from 72 to 73 and added two bools; the reader takes only these four fields by name.
        parent, fields = LAYOUTS[read_dye_motion.GESTURE]
        names = {name for name, _, _ in fields}
        self.assertLessEqual({'touchTracker', 'settings', 'eventHandler', '<RootObject>k__BackingField'}, names)
        self.assertFalse({'isRightButton', 'rightButtonDownNormalizedPosition'} & names)
        moved = (parent, [*fields, ('isMoved', 72, 'bool'), ('isRightButton', 73, 'bool'),
                          ('isRightButtonRotated', 74, 'bool'),
                          ('rightButtonDownNormalizedPosition', 76, 'UnityEngine.Vector2')])
        self.assertTrue(adaptive_build.layout_compatible((parent, fields), moved))

    def test_rejection_names_the_reviewed_fields_that_changed(self):
        actual = ('object', [('a', 20, 'int32'), ('other', 24, 'IntPtr')])
        self.assertEqual(adaptive_build.layout_difference(self.REFERENCE, actual),
                         'a expected 16 int32, client 20 int32; b expected 24 IntPtr, client absent')
        self.assertEqual(adaptive_build.layout_difference(self.REFERENCE, ('Base', [])), 'parent Base, expected object')
        self.assertIn('exact layout differs', adaptive_build.layout_difference(
            self.VALUE, ('System.ValueType', [*self.VALUE[1], ('z', 8, 'float')])))


@unittest.skipUnless((CLIENT / 'GameAssembly.dll').is_file(), 'TW client unavailable; point COLOR_STUDIO_TEST_TW_CLIENT at its appdata folder')
class LocalClientTests(unittest.TestCase):
    def test_current_client_resolves_with_located_or_registered_unity_layout(self):
        files = dict(gameassembly=CLIENT / 'GameAssembly.dll', unityplayer=CLIENT / 'UnityPlayer.dll',
                     metadata=CLIENT / 'MabinogiMobile_Data' / 'il2cpp_data' / 'Metadata' / 'global-metadata.dat')
        hashes = {kind: hashlib.sha256(path.read_bytes()).hexdigest() for kind, path in files.items()}
        adapter = adaptive_build.resolve_adapter(files, hashes)
        self.assertEqual(adapter.unity_layout.sha256, hashes['unityplayer'])
        self.assertEqual(adapter.managed_layout_id, 'dye-managed-v31-v1')

