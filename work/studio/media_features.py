"""Explain a missing Windows Media Feature Pack before OpenCV fails to load.

Windows N and KN editions ship without the Media Foundation libraries that
OpenCV links against, so ``import cv2`` fails with a bare DLL error. The check
runs before the Qt window is created and shows a localized system message.
"""
import os
import sys
from pathlib import Path

TITLE = 'ColorStudio'
MESSAGES = {
    '简体中文': '缺少 Windows 媒体功能包，染色工坊无法启动。\n\n'
              '这台电脑是 Windows N 或 KN 版，缺少图像组件需要的媒体功能。请打开“设置 → 系统 → 可选功能 → 添加可选功能”，'
              '安装“媒体功能包”（Media Feature Pack），重启电脑后再打开染色工坊。',
    '繁體中文': '缺少 Windows 媒體功能套件，染色工坊無法啟動。\n\n'
              '這台電腦是 Windows N 或 KN 版，缺少影像元件需要的媒體功能。請開啟「設定 → 系統 → 選用功能 → 新增選用功能」，'
              '安裝「媒體功能套件」（Media Feature Pack），重新啟動電腦後再開啟染色工坊。',
    'English': 'Color Studio cannot start because the Windows Media Feature Pack is missing.\n\n'
               'This PC runs a Windows N or KN edition, which lacks the media components the image library needs. '
               'Open Settings > System > Optional features > Add an optional feature, install "Media Feature Pack", '
               'restart the PC and open Color Studio again.',
    '日本語': 'Windows の Media Feature Pack がないため、染色工房を起動できません。\n\n'
             'このパソコンは Windows の N / KN エディションで、画像処理部品が必要とするメディア機能が含まれていません。'
             '「設定 → システム → オプション機能 → オプション機能を追加」から「Media Feature Pack」をインストールし、'
             'パソコンを再起動してから染色工房を開いてください。',
    '한국어': 'Windows 미디어 기능 팩이 없어 염색 공방을 시작할 수 없습니다.\n\n'
             '이 PC는 Windows N 또는 KN 에디션이라 이미지 구성 요소에 필요한 미디어 기능이 없습니다. '
             '"설정 → 시스템 → 선택적 기능 → 선택적 기능 추가"에서 "미디어 기능 팩"(Media Feature Pack)을 설치하고 '
             'PC를 다시 시작한 뒤 염색 공방을 열어 주세요.',
}


def _import_opencv():
    import cv2  # noqa: F401


def _load_media_foundation():
    import ctypes
    ctypes.WinDLL('mfplat.dll')


def opencv_unavailable(*, import_opencv=_import_opencv, load_media=_load_media_foundation):
    """None when OpenCV loads; 'media_features' when Media Foundation is absent; otherwise 'opencv'."""
    try:
        import_opencv()
        return None
    except (ImportError, OSError):
        if os.name == 'nt':
            try:
                load_media()
            except OSError:
                return 'media_features'
        return 'opencv'


def _language():
    """The saved interface language, read without loading the image modules."""
    try:
        import i18n
        from app_data import resolve_data_directory
        from ui_settings import read_settings
        from update_bootstrap import active_data_directory, installation_root
        # Same location as business.data_directory().
        frozen = getattr(sys, 'frozen', False)
        data = (active_data_directory(installation_root()) if frozen else None) or resolve_data_directory(
            (Path(sys.executable).resolve().parent if frozen else Path(__file__).resolve().parent) / 'data')
        return i18n.normalize_language(read_settings(data / 'settings.json').get('language'))
    except Exception:
        return '简体中文'


def missing_media_message(language):
    return MESSAGES.get(language, MESSAGES['简体中文'])


def report_missing_media_features():
    import ctypes
    ctypes.windll.user32.MessageBoxW(None, missing_media_message(_language()), TITLE, 0x10)
