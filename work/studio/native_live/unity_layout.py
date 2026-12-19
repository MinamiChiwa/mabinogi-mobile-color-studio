"""Locate UnityPlayer addresses and prove native offsets from Unity's own icalls.

Used only when UnityPlayer's hash is not registered. The engine version is not
a gate: the icall registration table (names and implementations) is Unity's
public binding contract, so the implementations of Screen.get_width/height,
RectTransform and Transform getters are the authority on where their fields
live. Every offset the readers use (build_adapters.NATIVE_OFFSETS) must appear
in those implementations in the expected instruction form; otherwise the file
is rejected and the detail names the item that differs. New offsets are never
guessed.

The viewport (letterbox origin and render scale) has no public getter and has
moved between engine versions. It is taken from Unity's own client/screen
coordinate conversions: code that holds the proven Screen object and reads two
integer origin fields followed, 16 bytes later, by two float scale fields it
multiplies or divides by. Every such conversion must agree on one offset.

Located addresses are checked again at run time: the Screen object's window
handle must equal the bound game window, GameAssembly's cached mouse getter
must equal the located entry, and the viewport must be identity or reproduce
the measured render size.
"""
import bisect
import re
import struct

import capstone
import numpy as np
import pefile

from .build_adapters import BuildUnsupported, NATIVE_OFFSETS, UnityLayout

MOUSE = 'UnityEngine.Input::get_mousePosition_Injected'
SCREEN_WIDTH = 'UnityEngine.Screen::get_width'
SCREEN_HEIGHT = 'UnityEngine.Screen::get_height'
RECT = 'UnityEngine.RectTransform::get_rect_Injected'
RECT_VECTORS = {
    'anchor_min': 'UnityEngine.RectTransform::get_anchorMin_Injected',
    'anchor_max': 'UnityEngine.RectTransform::get_anchorMax_Injected',
    'anchored_position': 'UnityEngine.RectTransform::get_anchoredPosition_Injected',
    'size_delta': 'UnityEngine.RectTransform::get_sizeDelta_Injected',
    'pivot': 'UnityEngine.RectTransform::get_pivot_Injected',
}
PARENT = 'UnityEngine.Transform::GetParent'
LOCAL_POSITION = 'UnityEngine.Transform::get_localPosition_Injected'
ICALLS = (MOUSE, SCREEN_WIDTH, SCREEN_HEIGHT, RECT, *RECT_VECTORS.values(), PARENT, LOCAL_POSITION)

_EXECUTE = 0x20000000
_WRITE = 0x80000000
_MAX_NAME = 256
_MAX_INSTRUCTIONS = 400
_MAX_CALLEES = 12
_FRAME = {capstone.x86.X86_REG_RSP, capstone.x86.X86_REG_RBP, capstone.x86.X86_REG_RIP}
_SCAN_CHUNK = 1 << 20
_MAX_FUNCTION = 0x4000
_SCALE_GAP = 0x10
_SCALE_OP = re.compile(rb'\xf3[\x40-\x4f]?\x0f[\x59\x5e]')
_VOLATILE = {getattr(capstone.x86, 'X86_REG_' + name) for name in ('RAX', 'RCX', 'RDX', 'R8', 'R9', 'R10', 'R11')}
_ALIASES = {}
for _names in (('RAX', 'EAX', 'AX', 'AL'), ('RBX', 'EBX', 'BX', 'BL'), ('RCX', 'ECX', 'CX', 'CL'),
               ('RDX', 'EDX', 'DX', 'DL'), ('RSI', 'ESI', 'SI', 'SIL'), ('RDI', 'EDI', 'DI', 'DIL'),
               ('RBP', 'EBP', 'BP', 'BPL'), ('RSP', 'ESP', 'SP', 'SPL'),
               *(('R%d' % i, 'R%dD' % i, 'R%dW' % i, 'R%dB' % i) for i in range(8, 16))):
    for _name in _names:
        _ALIASES[getattr(capstone.x86, 'X86_REG_' + _name)] = getattr(capstone.x86, 'X86_REG_' + _names[0])


class UnityEngineUnsupported(BuildUnsupported):
    """The UnityPlayer cannot be mapped onto the readers' native offsets."""
    capability_reason = 'unity_engine'

    def __init__(self, hashes, detail):
        super().__init__(hashes, 'Unsupported UnityPlayer build; native layout requires review: ' + detail)
        self.detail = detail


class UnityLayoutMismatch(ValueError):
    """A located layout failed its run-time check against the live process."""
    capability_reason = 'unity_engine'


class Section:
    def __init__(self, name, virtual_address, virtual_size, raw_offset, raw_size, characteristics):
        self.name = name
        self.va = virtual_address
        self.end = virtual_address + max(virtual_size, raw_size)
        self.raw_offset = raw_offset
        self.raw_size = raw_size
        self.executable = bool(characteristics & _EXECUTE)
        self.writable = bool(characteristics & _WRITE)

    def contains(self, rva, size=1):
        return self.va <= rva and rva + size <= self.end

    def backed(self, rva, size=1):
        """File bytes exist for the whole range (never loader zero-fill)."""
        return self.va <= rva and rva + size <= self.va + self.raw_size


class Image:
    """Read-only view of one PE file: sections, file-backed reads and unwind ranges."""

    def __init__(self, raw, base, sections, functions=(), version=None):
        self.raw = raw
        self.base = base
        self.sections = list(sections)
        self.functions = sorted(functions)
        self._starts = [begin for begin, _ in self.functions]
        self.version = version
        self.md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
        self.md.detail = True

    @classmethod
    def from_pe(cls, raw):
        pe = pefile.PE(data=raw, fast_load=True)
        try:
            if pe.FILE_HEADER.Machine != 0x8664 or pe.OPTIONAL_HEADER.Magic != 0x20b:
                raise ValueError('Unsupported UnityPlayer architecture')
            sections = [Section(s.Name.rstrip(b'\x00').decode('ascii', 'replace'), s.VirtualAddress,
                                s.Misc_VirtualSize, s.PointerToRawData, s.SizeOfRawData, s.Characteristics)
                        for s in pe.sections]
            directory = pe.OPTIONAL_HEADER.DATA_DIRECTORY[3]
            functions = []
            if directory.Size:
                if directory.Size % 12:
                    raise ValueError('Invalid UnityPlayer unwind table')
                offset = pe.get_offset_from_rva(directory.VirtualAddress)
                if offset + directory.Size > len(raw):
                    raise ValueError('UnityPlayer unwind table truncated')
                functions = [(begin, end) for begin, end, _ in struct.iter_unpack('<III', raw[offset:offset + directory.Size])
                             if begin < end]
            try:
                version = engine_version(pe)
            except ValueError:
                version = None
            return cls(raw, pe.OPTIONAL_HEADER.ImageBase, sections, functions, version)
        finally:
            pe.close()

    def section(self, rva, size=1):
        for section in self.sections:
            if section.contains(rva, size):
                return section
        return None

    def read(self, rva, size):
        section = self.section(rva, size)
        if section is None or not section.backed(rva, size):
            return None
        start = section.raw_offset + rva - section.va
        return self.raw[start:start + size]

    def u64(self, rva):
        raw = self.read(rva, 8)
        return None if raw is None else struct.unpack('<Q', raw)[0]

    def code(self, rva):
        section = self.section(rva)
        return section is not None and section.executable and section.backed(rva)

    def function_of(self, rva):
        """Unwind range containing rva, or None (leaf functions have none)."""
        index = bisect.bisect_right(self._starts, rva) - 1
        if index >= 0 and self.functions[index][0] <= rva < self.functions[index][1]:
            return self.functions[index]
        return None

    def rel32_sites(self, target, check=lambda: None):
        """Code RVAs p whose 32-bit value is a displacement to target (p + 4 + value)."""
        sites = []
        for section in self.sections:
            if not section.executable or not section.raw_size:
                continue
            data = self.raw[section.raw_offset:section.raw_offset + section.raw_size]
            for shift in range(4):
                values = np.frombuffer(data, dtype='<i4', offset=shift, count=(len(data) - shift) // 4)
                for start in range(0, len(values), _SCAN_CHUNK):
                    check()
                    chunk = values[start:start + _SCAN_CHUNK].astype(np.int64)
                    positions = section.va + shift + 4 * np.arange(start, start + len(chunk), dtype=np.int64)
                    sites.extend(positions[np.nonzero(positions + 4 + chunk == target)[0]].tolist())
        return sorted(sites)

    def body(self, rva):
        """Instructions of the function at rva: its unwind range, or up to the first return."""
        if not self.code(rva):
            raise ValueError('Function outside code')
        index = bisect.bisect_right(self._starts, rva) - 1
        end = None
        if index >= 0 and self.functions[index][0] == rva:
            end = self.functions[index][1]
        section = self.section(rva)
        limit = section.va + section.raw_size
        data = self.read(rva, min(end or limit, limit, rva + 0x1000) - rva)
        result = []
        for instruction in self.md.disasm(data, rva):
            result.append(instruction)
            if len(result) >= _MAX_INSTRUCTIONS:
                break
            if end is None and instruction.mnemonic in ('ret', 'jmp', 'int3'):
                break
        return result


def engine_version(pe):
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_RESOURCE']])
    infos = getattr(pe, 'VS_FIXEDFILEINFO', None)
    if not infos:
        raise ValueError('UnityPlayer version resource missing')
    info = infos[0]
    return (info.FileVersionMS >> 16, info.FileVersionMS & 0xffff, info.FileVersionLS >> 16)


# ---------------------------------------------------------------- icall table

def _name_at(image, rva):
    section = image.section(rva)
    if section is None or section.executable or not section.backed(rva, 2):
        return None
    raw = image.read(rva, min(_MAX_NAME, section.va + section.raw_size - rva)) or b''
    name = raw.split(b'\x00', 1)[0]
    if len(name) == len(raw) or b'::' not in name or not all(32 < c < 127 for c in name):
        return None
    return name


def icall_function(image, name, check=lambda: None):
    """Implementation RVA of one registered icall.

    The names are a contiguous run of string pointers; the implementations are
    a pointer run of the same length after or before it, optionally separated
    by one zero slot. Exactly one of the four placements must hold.
    """
    encoded = name.encode('ascii') + b'\x00'
    slots = []
    for section in image.sections:
        if section.executable or not section.raw_size:
            continue
        check()
        blob = image.raw[section.raw_offset:section.raw_offset + section.raw_size]
        for match in re.finditer(re.escape(encoded), blob):
            pointer = struct.pack('<Q', image.base + section.va + match.start())
            for table in image.sections:
                if table.executable or not table.raw_size:
                    continue
                data = image.raw[table.raw_offset:table.raw_offset + table.raw_size]
                slots += [(table, table.va + m.start()) for m in re.finditer(re.escape(pointer), data) if m.start() % 8 == 0]
    if len(slots) != 1:
        raise ValueError('icall name table entry not unique: ' + name)
    table, slot = slots[0]
    check()

    def is_name(rva):
        if not table.backed(rva, 8):
            return False
        value = image.u64(rva)
        return value is not None and value > image.base and _name_at(image, value - image.base) is not None

    first = last = slot
    while is_name(first - 8):
        first -= 8
    while is_name(last + 8):
        last += 8
    count = (last - first) // 8 + 1
    index = (slot - first) // 8

    def functions(start, gap):
        if any(not table.backed(rva, 8) or image.u64(rva) != 0 for rva in gap):
            return None
        if not table.backed(start, count * 8):
            return None
        values = struct.unpack('<%dQ' % count, image.read(start, count * 8))
        rvas = [value - image.base for value in values]
        return rvas if all(value > image.base and image.code(rva) for value, rva in zip(values, rvas)) else None

    candidates = [functions(last + 8, ()), functions(last + 16, (last + 8,)),
                  functions(first - 8 * count, ()), functions(first - 8 - 8 * count, (first - 8,))]
    valid = [rvas for rvas in candidates if rvas is not None]
    if len(valid) != 1:
        raise ValueError('icall implementation table %s: %s' % ('ambiguous' if valid else 'not found', name))
    return valid[0][index]


# ------------------------------------------------------------ instruction checks

def _memory(instruction, index):
    operands = instruction.operands
    if index >= len(operands) or operands[index].type != capstone.x86.X86_OP_MEM:
        return None
    return operands[index].mem


def _register(instruction, index):
    operands = instruction.operands
    if index >= len(operands) or operands[index].type != capstone.x86.X86_OP_REG:
        return None
    return operands[index].reg


def _object_load(instruction, size=None):
    """(base, disp) of a load from [base + disp] with no index, not a stack/RIP access."""
    if len(instruction.operands) != 2 or _register(instruction, 0) is None:
        return None
    memory = _memory(instruction, 1)
    if memory is None or memory.index != 0 or memory.base in _FRAME or memory.base == 0:
        return None
    if size is not None and instruction.operands[1].size != size:
        return None
    return memory.base, memory.disp


def _rip_target(instruction):
    memory = _memory(instruction, 1)
    if memory is None or memory.base != capstone.x86.X86_REG_RIP or memory.index != 0:
        return None
    return instruction.address + instruction.size + memory.disp


def _direct_target(instruction):
    if instruction.mnemonic not in ('call', 'jmp') or len(instruction.operands) != 1:
        return None
    operand = instruction.operands[0]
    return operand.imm if operand.type == capstone.x86.X86_OP_IMM else None


def _callees(image, body):
    result = []
    for instruction in body:
        target = _direct_target(instruction)
        if target is not None and image.code(target) and target not in result:
            result.append(target)
            if len(result) >= _MAX_CALLEES:
                break
    return result


def _global_accessor(image, rva):
    """Global read by a 'mov rax, [rip+g]; ret' accessor, else None."""
    body = image.body(rva)
    if (len(body) >= 2 and body[0].mnemonic == 'mov' and _register(body[0], 0) == capstone.x86.X86_REG_RAX
            and body[0].operands[1].size == 8 and body[1].mnemonic == 'ret'):
        return _rip_target(body[0])
    return None


def screen_field(image, function):
    """(global RVA, field offset) read by a Screen int getter: inline or via an accessor call."""
    holders = {}
    for instruction in image.body(function):
        target = _direct_target(instruction)
        if instruction.mnemonic == 'call' and target is not None:
            holders.pop(capstone.x86.X86_REG_RAX, None)
            if image.code(target):
                accessor = _global_accessor(image, target)
                if accessor is not None:
                    holders[capstone.x86.X86_REG_RAX] = accessor
            continue
        if instruction.mnemonic == 'mov' and len(instruction.operands) == 2:
            destination = _register(instruction, 0)
            source = _rip_target(instruction)
            if destination is not None and source is not None and instruction.operands[1].size == 8:
                holders[destination] = source
                continue
            load = _object_load(instruction, 4)
            if load is not None and load[0] in holders:
                return holders[load[0]], load[1]
        if instruction.mnemonic == 'ret':
            break
    raise ValueError('Screen getter does not read a global field')


def vector_field(image, function):
    """The only 8-byte float field an accessor loads from a native object."""
    found = {load[1] for instruction in image.body(function)
             if instruction.mnemonic in ('movsd', 'movq')
             for load in [_object_load(instruction, 8)] if load is not None}
    if len(found) != 1:
        raise ValueError('Accessor does not read exactly one 8-byte field')
    return found.pop()


def _bodies(image, function):
    body = image.body(function)
    yield body
    for callee in _callees(image, body):
        yield image.body(callee)


def rect_fields(image, function):
    """(rect offset, refresh flag offset): flag compared and rect block taken from one register."""
    results = set()
    for body in _bodies(image, function):
        flags = {}
        blocks = {}
        for instruction in body:
            memory = _memory(instruction, 0)
            if (instruction.mnemonic == 'cmp' and memory is not None and memory.index == 0
                    and memory.base not in _FRAME and instruction.operands[0].size == 1
                    and instruction.operands[1].type == capstone.x86.X86_OP_IMM and instruction.operands[1].imm == 0):
                flags.setdefault(memory.base, set()).add(memory.disp)
            if instruction.mnemonic == 'lea' or (instruction.mnemonic in ('movups', 'movaps', 'movdqu')
                                                  and len(instruction.operands) == 2
                                                  and instruction.operands[1].size == 16):
                load = _object_load(instruction)
                if load is not None:
                    blocks.setdefault(load[0], set()).add(load[1])
        for register in flags.keys() & blocks.keys():
            results |= {(block, flag) for block in blocks[register] for flag in flags[register]}
    if len(results) != 1:
        raise ValueError('RectTransform rect getter not recognized')
    return results.pop()


def pointer_fields(image, function):
    """Offsets of 8-byte pointer loads from native objects in the function."""
    return {load[1] for instruction in image.body(function) if instruction.mnemonic == 'mov'
            for load in [_object_load(instruction, 8)] if load is not None}


def hierarchy_fields(image, function):
    """(access offsets, local TRS array offset, stride) of the callee that reads a local position.

    The array offset is the field whose pointer becomes the base of the
    index*stride element access, not any pointer the function happens to load.
    """
    results = set()
    for body in _bodies(image, function):
        access = set()
        loaded = {}
        scaled = {}
        for instruction in body:
            load = _object_load(instruction)
            target = _register(instruction, 0)
            memory = _memory(instruction, 1)
            if load is not None and instruction.operands[1].size in (8, 16):
                access.add(load[1])
            if instruction.mnemonic == 'mov' and load is not None and instruction.operands[1].size == 8:
                loaded[target] = load[1]
                scaled.pop(target, None)
                continue
            if (instruction.mnemonic == 'lea' and memory is not None and target is not None
                    and memory.base == memory.index and memory.scale == 2 and memory.disp == 0):
                scaled[target] = 3
                loaded.pop(target, None)
                continue
            if (instruction.mnemonic == 'add' and target is not None and target in scaled
                    and _register(instruction, 1) == target):
                scaled[target] *= 2
                continue
            element = memory or _memory(instruction, 0)
            if (element is not None and element.index in scaled and element.scale == 8 and element.disp == 0
                    and element.base in loaded):
                results.add((frozenset(access), loaded[element.base], scaled[element.index] * 8))
            if target is not None:
                loaded.pop(target, None)
                scaled.pop(target, None)
    matches = {(array, stride) for access, array, stride in results if NATIVE_OFFSETS.transform_access in access}
    if len(matches) != 1:
        raise ValueError('Transform local position getter not recognized')
    return NATIVE_OFFSETS.transform_access, *matches.pop()


def _canonical(register):
    return _ALIASES.get(register, register)


def _viewport_reads(image, begin, end, screen_global, accessors):
    """Viewport offsets one function proves on registers holding the Screen object.

    Linear walk: a register holds the object after 'mov r64, [rip+global]', a
    call to a global accessor (rax), or a copy from a holder; it stops holding
    it when written or across a call (volatile registers).
    """
    code = image.read(begin, min(end, begin + _MAX_FUNCTION) - begin)
    if code is None or not _SCALE_OP.search(code):
        return set()
    holders = set()
    integers = set()
    scales = set()
    for instruction in image.md.disasm(code, begin):
        operands = instruction.operands
        target = _register(instruction, 0)
        target = None if target is None else _canonical(target)
        if instruction.mnemonic == 'call':
            holders -= _VOLATILE
            if _direct_target(instruction) in accessors:
                holders.add(capstone.x86.X86_REG_RAX)
            continue
        if instruction.mnemonic == 'mov' and target is not None and len(operands) == 2 and operands[1].size == 8:
            source = _register(instruction, 1)
            if _rip_target(instruction) == screen_global or (source is not None and _canonical(source) in holders):
                holders.add(target)
                continue
        memory = next((operand.mem for operand in operands if operand.type == capstone.x86.X86_OP_MEM), None)
        if memory is not None and memory.index == 0 and _canonical(memory.base) in holders:
            if instruction.mnemonic in ('divss', 'mulss'):
                scales.add(memory.disp)
            elif target is not None and instruction.mnemonic in ('movd', 'cvtsi2ss') and operands[1].size == 4:
                integers.add(memory.disp)
            elif target is not None and instruction.mnemonic in ('movups', 'movdqu') and operands[1].size == 16:
                integers.update(memory.disp + 4 * i for i in range(4))
        if target is not None and instruction.mnemonic not in ('cmp', 'test'):
            holders.discard(target)
    return {offset for offset in integers if offset + 4 in integers
            and offset + _SCALE_GAP in scales and offset + _SCALE_GAP + 4 in scales}


def screen_viewport(image, screen_global, check=lambda: None):
    """Viewport offset agreed by every Unity conversion that reads the Screen object."""
    loads = []
    accessors = set()
    for site in image.rel32_sites(screen_global, check):
        head = image.read(site - 3, 3)
        if head is not None and head[0] in (0x48, 0x4c) and head[1] == 0x8b and head[2] & 0xc7 == 0x05:
            loads.append(site - 3)
            if head == b'\x48\x8b\x05' and image.read(site + 4, 1) == b'\xc3':
                accessors.add(site - 3)
    calls = [site - 1 for accessor in sorted(accessors) for site in image.rel32_sites(accessor, check)
             if image.read(site - 1, 1) == b'\xe8']
    proofs = {}
    for begin, end in sorted({function for function in map(image.function_of, loads + calls) if function}):
        check()
        for offset in _viewport_reads(image, begin, end, screen_global, accessors):
            proofs.setdefault(offset, []).append(begin)
    if len(proofs) != 1:
        raise ValueError('Screen viewport %s' % (
            'ambiguous: ' + ', '.join(map(hex, sorted(proofs))) if proofs else 'conversion not found'))
    return next(iter(proofs))


# ---------------------------------------------------------------- the locator

def _expect(item, actual, expected):
    if actual != expected:
        raise ValueError('%s offset %s differs from reviewed %s' % (
            item, hex(actual) if isinstance(actual, int) else actual, hex(expected)))


def locate_in_image(image, check=lambda: None):
    """(mouse getter RVA, Screen global RVA, viewport offset) after every reader offset is proven."""
    functions = {}
    for name in ICALLS:
        check()
        functions[name] = icall_function(image, name, check)
    offsets = NATIVE_OFFSETS
    check()
    width_global, width = screen_field(image, functions[SCREEN_WIDTH])
    height_global, height = screen_field(image, functions[SCREEN_HEIGHT])
    if width_global != height_global:
        raise ValueError('Screen width and height read different globals')
    holder = image.section(width_global, 8)
    if holder is None or holder.executable or not holder.writable or width_global % 8:
        raise ValueError('Screen global not in writable data')
    _expect('Screen.width', width, offsets.screen_width)
    _expect('Screen.height', height, offsets.screen_height)
    check()
    for item, name in RECT_VECTORS.items():
        _expect('RectTransform.' + item, vector_field(image, functions[name]), getattr(offsets, item))
    rect, flag = rect_fields(image, functions[RECT])
    _expect('RectTransform.rect', rect, offsets.rect)
    _expect('RectTransform refresh flag', flag, offsets.rect_refresh)
    check()
    if offsets.transform_parent not in pointer_fields(image, functions[PARENT]):
        raise ValueError('Transform.parent offset %s not read by GetParent' % hex(offsets.transform_parent))
    _, array, stride = hierarchy_fields(image, functions[LOCAL_POSITION])
    _expect('Transform hierarchy local TRS', array, offsets.hierarchy_local_trs)
    _expect('Transform TRS stride', stride, offsets.trs_stride)
    check()
    return functions[MOUSE], width_global, screen_viewport(image, width_global, check)


def locate_unity_layout(path, sha256, *, check=lambda: None):
    """Return a located UnityLayout for this file, or raise UnityEngineUnsupported."""
    hashes = dict(unityplayer=sha256)
    check()
    try:
        with open(path, 'rb') as stream:
            raw = stream.read()
        image = Image.from_pe(raw)
        check()
        mouse, screen, viewport = locate_in_image(image, check)
    except (OSError, ValueError, IndexError, struct.error, pefile.PEFormatError, capstone.CsError) as exc:
        raise UnityEngineUnsupported(hashes, str(exc)) from exc
    version = '.'.join(map(str, image.version)) if image.version else 'unknown'
    return UnityLayout('located-%s-%s' % (version, sha256[:12]), sha256, mouse_getter_rva=mouse,
                       screen_global_rva=screen, viewport_offset=viewport,
                       mouse_cache_rva=None, located=True)
