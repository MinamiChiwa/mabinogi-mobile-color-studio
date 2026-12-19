"""Server-neutral build adapter registry.

The title/locale is a hint only. A fingerprint is required before any static
address or input backend is allowed to run.
"""
from dataclasses import dataclass,field

TW_BUILD='1675c2131534d0ab2fc053af8a2e394d326ba7d22eff0019734be96b1808678f'
TW_METADATA='3f6827a41d26ab50ef0051b881cb2c6dcab0c12aab5e95cc7da0071fae63a847'
KR_BUILD='bd9d827b7cd342c677c1e93a752f61c2e75a913d08ac9879ce285c852986ca08'
KR_METADATA='cdeed3914cc11325e9771047bdbe4bb0acf1733f16f01783418f753c2a6fde8a'
JP_BUILD='214a60312b572a5ca55514f8a4ed51459559c97d2527028afb596aadf7b428a4'
JP_METADATA='ff5bd8ef32c53d05322e2f961b3e05667c7350bcbf7bd7a466d83468123666bb'
UNITY_BUILD='e969642866c2195f16a0bd0e52ff8ffe87cad5b213fda9a62ca1564970e2fa26'


@dataclass(frozen=True)
class NativeOffsets:
    """UnityPlayer native object offsets the readers use; reading and locating share this copy.

    An unregistered UnityPlayer must have these offsets proven by Unity's own icall
    implementations (see unity_layout). The window handle has no public getter and is
    covered by the runtime check. The viewport position moves with the engine version
    and is not fixed here, see UnityLayout.viewport_offset.
    """
    managed_native:int=0x10
    screen_hwnd:int=0xe0
    screen_width:int=0xfc
    screen_height:int=0x108
    rect:int=0xb8
    anchor_min:int=0xc8
    anchor_max:int=0xd0
    anchored_position:int=0xd8
    size_delta:int=0xe0
    pivot:int=0xe8
    rect_refresh:int=0xf1
    transform_parent:int=0x90
    transform_access:int=0x38
    hierarchy_local_trs:int=0x18
    trs_stride:int=48

NATIVE_OFFSETS=NativeOffsets()
# From rect on: rect(4f), anchorMin, anchorMax, anchoredPosition, sizeDelta, pivot (2f each); the readers take all 14 floats in one read.
assert [NATIVE_OFFSETS.anchor_min,NATIVE_OFFSETS.anchor_max,NATIVE_OFFSETS.anchored_position,
        NATIVE_OFFSETS.size_delta,NATIVE_OFFSETS.pivot]==[NATIVE_OFFSETS.rect+16+8*i for i in range(5)]

@dataclass(frozen=True)
class UnityLayout:
    layout_id:str
    sha256:str
    mouse_getter_rva:int=0x185310
    screen_global_rva:int=0x1b23390
    viewport_offset:int=0x120
    # Mouse cache for read-only diagnostics; layouts located from file features lack it.
    mouse_cache_rva:int|None=0x1ae5628
    located:bool=False

UNITY_LAYOUT=UnityLayout('unity-2021.3.51p3-x64',UNITY_BUILD)
# UnityPlayer builds of the registered engine version located from static file
# features in this process; kept in memory only, never loaded from files or caches.
_LOCATED_UNITY={}


def register_located_unity(layout):
    if not layout.located:raise ValueError('Only located Unity layouts are registered at run time')
    _LOCATED_UNITY[layout.sha256]=layout
    return layout


def unity_layout_for(sha256):
    """Registered or located-in-this-process UnityPlayer layout; None for an unknown file."""
    return UNITY_LAYOUT if sha256==UNITY_LAYOUT.sha256 else _LOCATED_UNITY.get(sha256)


def supported_unityplayer(sha256):
    return unity_layout_for(sha256) is not None

@dataclass(frozen=True)
class BuildAdapter:
    adapter_id:str
    gameassembly_sha256:str
    metadata_sha256:str
    palette_class_rva:int
    input_backend_id:str
    region_layouts:tuple=(2,3)
    palette_uninitialized_marker:int=0x20035507
    input_class_rva:int=0x1074fa20
    input_class_uninitialized_marker:int=0x20041b49
    mouse_getter_cache_rva:int=0x11100078
    capability:str='input_verified'
    managed_layout_id:str='dye-managed-v31-v1'
    managed_layout_evidence_sha256:str='tw-original-verified-runtime-layouts'
    unity_layout:UnityLayout=UNITY_LAYOUT
    _discovery_authority:object=field(default=None,repr=False,compare=False)

    @property
    def input_verified(self):return self.capability=='input_verified'

    def diagnostic(self):
        from .adaptive_build import is_adaptive
        return dict(adapter_id=self.adapter_id,capability=self.capability,input_verified=self.input_verified,
            adaptive_discovery_verified=is_adaptive(self),
            managed_layout_id=self.managed_layout_id,managed_layout_evidence_sha256=self.managed_layout_evidence_sha256,
            unity_layout_id=self.unity_layout.layout_id,region_layouts=list(self.region_layouts))

TW_ADAPTER=BuildAdapter('unity-static-v1',TW_BUILD,TW_METADATA,0x106c9010,'legacy-mouse-v1')
KR_ADAPTER=BuildAdapter('kr-20261012-research-candidate',KR_BUILD,KR_METADATA,0x10d1bf18,'legacy-mouse-v1',
    palette_uninitialized_marker=0x20036bfb,input_class_rva=0x10d7e580,input_class_uninitialized_marker=0x20043315,
    mouse_getter_cache_rva=0x11694ce8,capability='diagnostic_only',
    managed_layout_evidence_sha256='ae9f8974b2b3a54c9cf49832cea394824fe43408905bc71f81a66744138fd90a')
KR_20261016_ADAPTER=BuildAdapter('kr-20261016-static-candidate',
    '6bd11b074630ffd718301ba7ccb65af9c4505b6034aea0b1f6b2004b86f3f409',
    '3fa44401ae69c9e782081e10eab7ce5f7e156e2ec5a86dc42847084550f0939c',
    0x1117f2e8,'legacy-mouse-v1',palette_uninitialized_marker=0x20038007,
    input_class_rva=0x1121ebd0,input_class_uninitialized_marker=0x20044b51,
    mouse_getter_cache_rva=0x11d68be0,capability='diagnostic_only',
    managed_layout_evidence_sha256='8019a8e0ab4cf4dc163659db88bd934d8752b36e0b5a9aaf47fb4f497650f1ab')
JP_ADAPTER=BuildAdapter('jp-20261012-research-candidate',JP_BUILD,JP_METADATA,0x10909e58,'legacy-mouse-v1',
    palette_uninitialized_marker=0x20035ba5,input_class_rva=0x10959120,input_class_uninitialized_marker=0x20042105,
    mouse_getter_cache_rva=0x11308df8,capability='diagnostic_only',
    managed_layout_evidence_sha256='c149e7844a9be83eebf3038f342f5905d180ea344cb6a60689b2100816d2a2cd')
KNOWN=(TW_ADAPTER,KR_ADAPTER,KR_20261016_ADAPTER,JP_ADAPTER)
VALIDATION_ADAPTERS=(KR_ADAPTER,KR_20261016_ADAPTER,JP_ADAPTER)
SERVER_ADAPTERS=dict(tw=TW_ADAPTER,kr=KR_ADAPTER,jp=JP_ADAPTER)
SERVER_BUILD_ADAPTERS=dict(tw=(TW_ADAPTER,),kr=(KR_ADAPTER,KR_20261016_ADAPTER),jp=(JP_ADAPTER,))

class BuildUnsupported(ValueError):
    def __init__(self,hashes,message='Unsupported game/metadata build for static object walk'):
        self.hashes=dict(hashes);super().__init__(message)

def select_adapter(hashes):
    for adapter in KNOWN:
        if (hashes.get('gameassembly')==adapter.gameassembly_sha256 and hashes.get('metadata')==adapter.metadata_sha256
                and hashes.get('unityplayer')==adapter.unity_layout.sha256):return adapter
    raise BuildUnsupported(hashes)


def input_is_allowed(backend):
    from .adaptive_build import session_input_allowed
    adapter=getattr(backend,'adapter',None)
    return adapter is None or adapter.input_verified or (
        adapter in VALIDATION_ADAPTERS and getattr(backend,'validation_input_enabled',False) is True) or session_input_allowed(backend)


def require_input_capability(backend):
    if not input_is_allowed(backend):
        raise ValueError('This game build still requires live input verification')


def enable_known_validation_input(backend,adapter_id):
    """Explicit test launch only; discoveries/config JSON never authorize input."""
    expected=next((a for a in VALIDATION_ADAPTERS if a.adapter_id==adapter_id),None)
    if expected is None or getattr(backend,'adapter',None)!=expected:
        raise ValueError('Validation input requires the exact registered game build')
    backend.validation_input_enabled=True


def enable_selected_server_input(backend,server):
    """Bind a registered build or arm session verification for shared TW/KR discovery."""
    expected=getattr(backend,'adapter',None)
    from .adaptive_build import is_adaptive
    if is_adaptive(expected):
        if server not in ('tw','kr'):
            raise ValueError('所选服务器与客户端版本不匹配，请检查服务器和游戏窗口。')
        backend._adaptive_selected_server=server
        backend._adaptive_input_session=None
        return
    if expected not in SERVER_BUILD_ADAPTERS.get(server,()):
        raise ValueError('所选服务器与客户端版本不匹配，请检查服务器和游戏窗口。')
    if not expected.input_verified:enable_known_validation_input(backend,expected.adapter_id)
