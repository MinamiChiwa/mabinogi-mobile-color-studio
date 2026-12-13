"""Qt application lifecycle: QML integrity, closing safely, update confirmation, update dialog."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest
from PySide6.QtGui import QGuiApplication

from conftest import wait_until


class FakeThread:
    def __init__(self):
        self.started = False

    def start(self):
        self.started = True


class FakeWindow:
    def __init__(self):
        self.shown = False

    def show(self):
        self.shown = True

    def setProperty(self, name, value):
        setattr(self, name, value)


class FakeRunner:
    def __init__(self):
        self.stops = []

    def request_stop(self, source):
        self.stops.append(source)


@pytest.fixture
def quits(monkeypatch):
    calls = []
    monkeypatch.setattr(QGuiApplication, 'quit', staticmethod(lambda: calls.append(True)))
    return calls


@pytest.fixture
def make_host(qapp, data_dir, monkeypatch):
    """Build a QtHost against an empty data directory, without global hotkeys."""
    from qt_ui.host import QtHost
    hosts = []

    def make(argv=('app',)):
        monkeypatch.setattr(sys, 'argv', list(argv))
        host = QtHost()
        host._hotkey_thread = FakeThread()
        hosts.append(host)
        return host

    yield make
    for host in hosts:
        host.shutdown()


def test_every_qml_file_compiles(qapp):
    from update_bootstrap import qml_health_check
    qml_health_check()


def test_main_window_loads_without_warnings(qapp, make_host):
    from PySide6.QtCore import QUrl
    from PySide6.QtQml import QQmlApplicationEngine
    from qt_ui import QML_DIR

    host = make_host()
    engine = QQmlApplicationEngine()
    warnings = []
    engine.warnings.connect(lambda ws: warnings.extend(w.toString() for w in ws))
    engine.addImportPath(str(QML_DIR))
    engine.rootContext().setContextProperty('uiState', host.state)
    engine.rootContext().setContextProperty('bridge', host.bridge)
    engine.rootContext().setContextProperty('launchVisible', False)
    engine.load(QUrl.fromLocalFile(str(QML_DIR / 'Main.qml')))
    qapp.processEvents()
    assert engine.rootObjects() and engine.rootObjects()[0].property('uiStateReady') is True
    assert warnings == []


def test_header_actions_stay_in_one_row_or_wrap_above_environment_bar(qapp, make_host):
    """Wide windows keep the header buttons in one row; narrow ones wrap them, never over the next bar."""
    from PySide6.QtCore import QUrl
    from PySide6.QtQml import QQmlApplicationEngine
    from qt_ui import QML_DIR

    host = make_host()
    engine = QQmlApplicationEngine()
    engine.addImportPath(str(QML_DIR))
    for name, value in [('uiState', host.state), ('bridge', host.bridge), ('launchVisible', False)]:
        engine.rootContext().setContextProperty(name, value)
    engine.load(QUrl.fromLocalFile(str(QML_DIR / 'Main.qml')))
    window = engine.rootObjects()[0]

    def items(item):
        yield item
        for child in item.childItems():
            yield from items(child)

    def layout(width):
        found = {v.objectName(): v for v in items(window.contentItem())}
        rects = []
        for name, item in found.items():
            if name == 'themeBtn' or name.startswith('hdrBtn_'):
                point = item.mapToScene(item.boundingRect().topLeft())
                rects.append((point.x(), point.y(), item.width(), item.height()))
        env_top = found['envBar'].mapToScene(found['envBar'].boundingRect().topLeft()).y()
        return rects, env_top

    def settled(width):
        rects, env_top = layout(width)
        return rects and all(y + h <= env_top and x + w <= width for x, y, w, h in rects)

    for width in (1280, 360):
        window.setWidth(width)
        window.setHeight(752)
        window.show()
        assert wait_until(qapp, lambda: settled(width)), (width, layout(width))
        if width == 1280:
            assert len({y for _, y, _, _ in layout(width)[0]}) == 1
    window.hide()


def test_close_while_searching_stops_first_then_quits(qapp, make_host, quits):
    host = make_host()
    host.busy, host.runner = True, FakeRunner()

    host.close()
    assert host.runner.stops == ['window_close'] and quits == []

    host.busy = False  # the worker reports 'finished'
    assert wait_until(qapp, lambda: quits == [True])
    assert host._hotkeys_stop.is_set()


def test_close_when_idle_saves_profile_and_quits(qapp, make_host, quits, data_dir):
    host = make_host()
    host.cards[0].target.set('#123456')
    host.close()
    assert quits == [True]
    assert json.loads((data_dir / 'profile.json').read_text(encoding='utf-8'))['regions'][0]['target'] == '#123456'


@pytest.mark.parametrize('trigger', ['window', 'button'])
@pytest.mark.parametrize('overlay_status', ['unused', 'result', 'dismissed'])
def test_real_qt_loop_exits_after_close_request(tmp_path, trigger, overlay_status):
    """Do not mock quit: a rejecting QML window can prevent Qt from exiting."""
    script = '''
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / 'work/studio'))
from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle
QQuickStyle.setStyle('Basic')
app = QGuiApplication(['test-close'])
app.setQuitOnLastWindowClosed(False)
import business
business.DATA = Path(sys.argv[1]); business.DATA.mkdir()
from qt_ui.host import QtHost
from qt_ui import QML_DIR
host = QtHost()
engine = QQmlApplicationEngine()
for name, value in dict(uiState=host.state, bridge=host.bridge, launchVisible=True).items():
    engine.rootContext().setContextProperty(name, value)
engine.load(QUrl.fromLocalFile(str(QML_DIR / 'Main.qml')))
assert engine.rootObjects()
window = engine.rootObjects()[0]; host.window = window
if sys.argv[3] != 'unused':
    # Display a completed search result without running a search or game inputs.
    host.overlay._prepare_native = lambda: None
    host.overlay._ensure_window().show()
    host.overlay._finish()
    if sys.argv[3] == 'dismissed':
        host.overlay.dismiss()
QTimer.singleShot(20, window.close if sys.argv[2] == 'window' else host.bridge.requestClose)
QTimer.singleShot(2000, lambda: app.exit(71))
sys.exit(app.exec())
'''
    result = subprocess.run([sys.executable, '-c', script, str(tmp_path/'data'), trigger, overlay_status],
        cwd=Path(__file__).resolve().parents[1], env={**os.environ, 'QT_QPA_PLATFORM': 'offscreen'},
        capture_output=True, text=True, timeout=20)
    assert result.returncode == 0, result.stdout + result.stderr


def update_transaction(tmp_path, status):
    tx = tmp_path / 'tx'
    tx.mkdir()
    (tx / 'transaction.json').write_text(json.dumps({'token': 't', 'version': '0.5.0'}), encoding='utf-8')
    (tx / 'state.json').write_text(json.dumps({'status': status}), encoding='utf-8')
    return tx


def test_update_ready_waits_for_commit_before_enabling(qapp, make_host, tmp_path, monkeypatch, quits):
    import update_bootstrap
    tx = update_transaction(tmp_path, 'pending_health')
    ready = []
    monkeypatch.setattr(update_bootstrap, 'signal_ready', ready.append)
    monkeypatch.setattr(update_bootstrap, 'helper_alive', lambda _tx: True)
    host = make_host(('app', '--update-ready', str(tx)))
    host.window = FakeWindow()
    monkeypatch.setattr(host.updater, 'check', lambda *a, **k: None)

    host.start_services()
    assert wait_until(qapp, lambda: ready == [tx])
    assert host.update_health_pending and not host._hotkey_thread.started
    assert host.state.startEnabled is False

    (tx / 'state.json').write_text(json.dumps({'status': 'committed'}), encoding='utf-8')
    assert wait_until(qapp, lambda: host.window.shown)
    assert not host.update_health_pending and host._hotkey_thread.started
    assert host.state.startEnabled is True and quits == []


def test_update_ready_exits_when_helper_rolls_back(qapp, make_host, tmp_path, monkeypatch, quits):
    import update_bootstrap
    tx = update_transaction(tmp_path, 'pending_health')
    monkeypatch.setattr(update_bootstrap, 'signal_ready', lambda _tx: None)
    monkeypatch.setattr(update_bootstrap, 'helper_alive', lambda _tx: False)
    host = make_host(('app', '--update-ready', str(tx)))
    host.window = FakeWindow()

    host.start_services()
    assert wait_until(qapp, lambda: quits == [True])
    assert not host.window.shown


def test_installer_exit_request_closes_app(qapp, make_host, quits):
    host = make_host()
    host.update_ui.handle({'kind': 'exit_requested'})
    assert quits == [True]


def test_header_update_button_opens_full_update_dialog(qapp, make_host):
    host = make_host()
    host.bridge.headerAction('update')
    qapp.processEvents()
    window = host.update_ui._window
    assert window is not None
    actions = [row['key'] for row in host.update_ui.view['actions']]
    assert actions == ['check', 'download', 'install', 'cancel', 'ignore', 'later']
    window.close()
