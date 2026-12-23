"""Precise search reads the palette's place however many UI nodes the game keeps under one root."""
import struct

import pytest

from native_live import read_native_transform as transform
from native_live.build_adapters import NATIVE_OFFSETS


class Hierarchy:
    """Sparse game memory holding only the selected node's ancestry, child to root, in a hierarchy of any size."""

    def __init__(self, capacity, indices, stored_capacity=None):
        self.memory = {}
        self.managed, data, trs, parents, natives = 0x10000, 0x20000, 0x100000000, 0x200000000, 0x300000000
        native = lambda position: 0x40000 + position * 0x1000
        self.put(self.managed, '<Q', 0x9000)
        self.put(self.managed + NATIVE_OFFSETS.managed_native, '<Q', native(0))
        self.put(data, '<Qi', 0, 0)
        self.put(data + 0x10, '<i', capacity if stored_capacity is None else stored_capacity)
        self.put(data + NATIVE_OFFSETS.hierarchy_local_trs, '<Q', trs)
        self.put(data + 0x20, '<Q', parents)
        self.put(data + 0x30, '<Q', natives)
        for position, index in enumerate(indices):
            last = position == len(indices) - 1
            self.put(native(position) + NATIVE_OFFSETS.transform_access, '<Qi', data, index)
            self.put(native(position) + NATIVE_OFFSETS.transform_parent, '<Q', 0 if last else native(position + 1))
            self.put(natives + index * 8, '<Q', native(position))
            self.put(parents + index * 4, '<i', -1 if last else indices[position + 1])
            self.put(trs + index * NATIVE_OFFSETS.trs_stride, '<12f', 10 * (position + 1), 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0)

    def put(self, address, layout, *values):
        self.memory[address] = struct.pack(layout, *values)

    def read(self, address, size):
        return self.memory[address][:size]

    def class_name(self, address):
        return 'UnityEngine.RectTransform'


@pytest.fixture(autouse=True)
def supported(monkeypatch):
    monkeypatch.setattr(transform, 'supported_unityplayer', lambda sha256: True)


def read(hierarchy):
    return transform.read_native_transform_matrix(hierarchy, hierarchy.managed, unityplayer_sha256='c')


@pytest.mark.parametrize('capacity', [64, 65536, 65538, 131072, 1 << 20])
def test_the_ancestry_is_read_in_a_hierarchy_of_any_size(capacity):
    result = read(Hierarchy(capacity, [capacity - 1, capacity // 2, 0]))
    assert (result['capacity_slots'], result['selected_index']) == (capacity, capacity - 1)
    assert [row['index'] for row in result['ancestry']] == [capacity - 1, capacity // 2, 0]
    assert [row[3] for row in result['local_to_world_matrix']][:3] == [60, 0, 0]


@pytest.mark.parametrize('stored, message', [
    (0, 'Invalid hierarchy capacity: 0'), (-5, 'Invalid hierarchy capacity: -5'),
    (0x7f7f7f7f, 'Invalid hierarchy capacity: 2139062143'), (32, 'Invalid hierarchy selected index: 63 of 32')])
def test_implausible_sizes_are_still_refused_with_the_value_read(stored, message):
    with pytest.raises(ValueError) as raised:
        read(Hierarchy(64, [63, 0], stored_capacity=stored))
    assert str(raised.value) == message


def test_a_large_hierarchy_keeps_the_backlink_checks():
    hierarchy = Hierarchy(131072, [100000, 0])
    hierarchy.put(0x300000000 + 100000 * 8, '<Q', 0x41000)
    with pytest.raises(ValueError, match='backlink mismatch'):
        read(hierarchy)
