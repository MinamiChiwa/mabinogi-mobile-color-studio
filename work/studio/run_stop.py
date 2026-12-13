"""Keep the first observed stop source without inferring a player's intent."""
import threading
import time


class StopEvent(threading.Event):
    def __init__(self):
        super().__init__();self._source_lock=threading.Lock();self._diagnostic=None

    def request(self,source,**details):
        with self._source_lock:
            if not self.is_set():
                self._diagnostic=dict(details,source=source,requested_monotonic=time.monotonic())
                super().set()

    def set(self):self.request('unattributed_stop_flag')

    def clear(self):
        with self._source_lock:self._diagnostic=None;super().clear()

    def diagnostic(self):
        with self._source_lock:return None if self._diagnostic is None else dict(self._diagnostic)


def request_stop(event,source,**details):
    request=getattr(event,'request',None)
    if callable(request):request(source,**details)
    else:event.set()


def stop_diagnostic(event):
    reader=getattr(event,'diagnostic',None)
    if callable(reader):return reader()
    return dict(source='unattributed_stop_flag') if event.is_set() else None


def interruption_reason(error,diagnostic):
    if '游戏失去焦点' in error:return 'focus_lost'
    if '窗口位置或尺寸' in error:return 'window_changed'
    if '无法激活游戏' in error:return 'activation_failed'
    source=(diagnostic or {}).get('source')
    return {'ui_button':'user_stop','main_stop_button':'user_stop','overlay_stop_button':'user_stop','window_close':'window_closed',
            'hotkey_message':'stop_hotkey','hotkey_poll':'stop_key_detected',
            'native_f9_poll':'stop_key_detected','screenshot_f9_poll':'stop_key_detected',
            'unattributed_stop_flag':'stop_signal_unknown'
            }.get(source,'unknown_interruption')


# Third-party packages bundled with the tool; frames inside them are not the tool's own code.
_THIRD_PARTY = {'numpy', 'cv2', 'scipy', 'PIL', 'pytesseract', 'pefile', 'capstone', 'PySide6',
                'shiboken6', 'httpx', 'httpcore', 'cryptography', 'packaging', 'opencc'}


def exception_detail(exc):
    """Cause code of an internal error: exception type and the innermost tool module and line.

    For diagnostics only; it contains no paths and no exception text.
    """
    import sys,traceback
    name=type(exc).__name__[:24]
    own=None
    for frame,line in traceback.walk_tb(exc.__traceback__):
        module=str(frame.f_globals.get('__name__') or '')
        top=module.split('.')[0]
        if module and top not in sys.stdlib_module_names and top not in _THIRD_PARTY:
            own=(module.rsplit('.',1)[-1][:20],line)
    if own is None:return 'exception.'+name
    return 'exception.%s.%s.%d'%(name,own[0],own[1] or 0)
