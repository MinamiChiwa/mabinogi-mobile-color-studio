# ColorStudio 0.5.1

## 简体中文

- 精准寻色修复兼容客户端上误报“版本不适配”的地址发现问题；游戏只更新引擎文件且仍为同一 Unity 版本时，自动定位所需位置，不必等待工具更新。
- 精准寻色支持全屏低分辨率和游戏内分辨率缩放；无法换算时提示改为窗口化。
- 色卡上的色码文字认错或认不出时，改按色块颜色核对，修复台服当前客户端停在“本局色卡布局识别未完成”的问题。
- 核对未通过时逐张色卡说明原因；游戏窗口被其他窗口遮挡，或文字识别连续超时，会提前结束，不再等到时限。
- “暂不可用”细分为窗口、输入、进程变化、显示缩放等具体原因；游戏输入被辅助功能接管时单独提示。
- 程序放在含中文的文件夹中也能读出色码；较慢的电脑按实际耗时放宽识别时限，超时后重试一次。同时修复读取失败后资源未释放的问题。
- 截图寻色等待重试期间不再把上一轮读数当作当前颜色，结束时显示为“上次实测（当前未确认）”；浮窗倒计时保持准确。
- 寻色期间主窗口压在游戏画面上时不会被截进截图（Windows 10 2004 及以上）。
- 随包文字识别组件固定版本并补齐依赖库许可；Windows N/KN 版缺少媒体功能包时显示安装说明，不再直接退出。
- 顶部新增“支持作者”入口；顶部按钮在宽窗口排成一行，窗口较窄或文字较长时整体换到第二行。

**安装与更新**

- 首次安装：下载 `ColorStudio-v0.5.1-Windows-x64.zip`，完整解压后运行 `ColorStudio.exe`。
- 已安装用户：检查更新，下载后安装并重启。手动升级请保留实际使用的 `data` 目录。
- 发布页的 `blob-` 文件供更新器使用，无需手动下载。[更新指南](automatic-updates.md)

## 繁體中文

- 精準尋色修正相容客戶端誤報「版本不適配」的位址探索問題；遊戲只更新引擎檔案且仍為同一 Unity 版本時，自動定位所需位置，不必等待工具更新。
- 精準尋色支援全螢幕低解析度與遊戲內解析度縮放；無法換算時提示改為視窗模式。
- 色卡上的色碼文字辨識錯誤或無法辨識時，改依色塊顏色核對，修正台服目前客戶端停在色卡配置辨識未完成的問題。
- 核對未通過時逐張色卡說明原因；遊戲視窗被其他視窗遮住，或文字辨識連續逾時，會提前結束，不再等到時限。
- 「暫不可用」細分為視窗、輸入、程序變更、顯示縮放等具體原因；遊戲輸入被輔助功能接管時另行提示。
- 程式放在含中文的資料夾中也能讀出色碼；較慢的電腦依實際耗時放寬辨識時限，逾時後重試一次。同時修正讀取失敗後資源未釋放的問題。
- 截圖尋色等待重試期間不再把上一輪讀數當作目前顏色，結束時顯示為「上次實測（目前未確認）」；浮窗倒數保持準確。
- 尋色期間主視窗蓋在遊戲畫面上時不會被截入截圖（Windows 10 2004 以上）。
- 隨附的文字辨識元件固定版本並補齊相依程式庫授權；Windows N/KN 版缺少媒體功能套件時顯示安裝說明，不再直接結束。
- 頂部新增「支持作者」入口；頂部按鈕在寬視窗排成一列，視窗較窄或文字較長時整體換到第二列。

**安裝與更新**

- 首次安裝：下載 `ColorStudio-v0.5.1-Windows-x64.zip`，完整解壓縮後執行 `ColorStudio.exe`。
- 已安裝使用者：檢查更新，下載後安裝並重新啟動。手動升級請保留實際使用的 `data`。
- 發布頁的 `blob-` 檔案由更新程式使用，不必手動下載。[更新指南](automatic-updates.zh-TW.md)

## English

- Precise Search no longer reports a false unsupported version on compatible clients because of address discovery errors. When a game update only replaces the engine files and keeps the same Unity version, the required locations are found automatically without waiting for a tool update.
- Precise Search supports fullscreen low resolutions and in-game resolution scaling. If the mapping cannot be resolved, it asks you to switch to windowed mode.
- When a card's color code text is misread or unreadable, its swatch color is checked instead. This fixes searches on the current Taiwan client stopping while the card layout is being recognized.
- If verification fails, each card shows its own reason. The search ends early when the game window is covered by another window or text recognition keeps timing out, instead of waiting for the time limit.
- "Unavailable" now names the specific cause, such as the window, input, a process change or display scaling, and reports when game input is taken over by an assist feature.
- Color codes can be read when the program folder path contains Chinese characters. On slower PCs, the recognition time limit adapts to the measured speed and a timed-out read is retried once. Resources are now released after a failed read.
- While Screenshot Search waits to retry, the previous reading is no longer shown as the current color, and the final reading is labeled "Last measured colors (current state unconfirmed)". The overlay countdown stays accurate.
- During a search, the main window is excluded from screenshots when it covers the game (Windows 10 2004 or later).
- The bundled text recognition component is pinned to a fixed version and ships with the licenses of its libraries. Windows N/KN editions without the Media Feature Pack show installation instructions instead of closing.
- A "Support the creator" entry was added to the header. Header buttons stay in one row on wide windows and move to a second row together when the window is narrow or the labels are long.

**Install and update**

- First install: download `ColorStudio-v0.5.1-Windows-x64.zip`, extract the entire archive and run `ColorStudio.exe`.
- Existing users: check for updates, download, then install and restart. For manual upgrades, keep your active `data` directory.
- The updater uses the release's `blob-` files automatically; do not download them manually. [Update guide](automatic-updates.en.md)

## 日本語

- 精密検索で、互換性のあるクライアントでもアドレス検出の誤りにより未対応バージョンと表示される問題を修正しました。ゲーム更新がエンジンファイルのみで Unity のバージョンが同じ場合は、必要な位置を自動で特定し、ツールの更新を待つ必要がありません。
- 精密検索がフルスクリーンの低解像度とゲーム内の解像度スケーリングに対応しました。換算できない場合はウィンドウモードへの切り替えを案内します。
- カードの色コード文字を誤認識または認識できない場合は色見本の色で確認し、台湾版の現行クライアントでカード配置の認識中に止まる問題を修正しました。
- 確認に失敗した場合はカードごとに理由を表示します。ゲーム画面がほかのウィンドウに隠れている場合や文字認識のタイムアウトが続く場合は、制限時間を待たずに終了します。
- 「利用不可」の理由をウィンドウ、入力、プロセスの変化、表示スケーリングなどに分けて表示し、ゲーム入力が補助機能に引き継がれている場合も個別に案内します。
- プログラムのフォルダーパスに中国語が含まれていても色コードを読み取れます。処理の遅い PC では実測時間に合わせて認識の制限時間を延ばし、タイムアウト時に一度だけ再試行します。読み取り失敗後のリソース解放も修正しました。
- スクリーンショット検索で再試行を待つ間、前回の読み取り値を現在の色として表示しなくなり、終了時は「前回の実測（現在は未確認）」として表示します。フローティングウィンドウのカウントダウンも正確になりました。
- 検索中にメイン画面がゲーム画面に重なっていても、スクリーンショットに写り込みません（Windows 10 2004 以降）。
- 同梱の文字認識コンポーネントのバージョンを固定し、依存ライブラリのライセンスを同梱しました。メディア機能パックのない Windows N/KN 版では、終了せずにインストール方法を表示します。
- ヘッダーに「作者を支援」を追加しました。ヘッダーのボタンは広いウィンドウでは一列に並び、狭い場合や文字が長い言語では二段目にまとめて移ります。

**インストール・更新方法**

- 初回インストール：`ColorStudio-v0.5.1-Windows-x64.zip` をすべて展開し、`ColorStudio.exe` を実行してください。
- インストール済みの場合：更新を確認・ダウンロードし、インストールして再起動します。手動更新では使用中の `data` を保持してください。
- 公開ファイルの `blob-` は更新プログラム用のため、手動ダウンロードは不要です。[更新ガイド](automatic-updates.ja.md)

## 한국어

- 정밀 검색에서 호환되는 클라이언트인데도 주소 탐색 오류로 버전 미지원이 표시되던 문제를 수정했습니다. 게임 업데이트가 엔진 파일만 바꾸고 Unity 버전이 같으면 필요한 위치를 자동으로 찾아, 도구 업데이트를 기다릴 필요가 없습니다.
- 정밀 검색이 전체 화면 저해상도와 게임 내 해상도 스케일링을 지원합니다. 환산할 수 없으면 창 모드로 바꾸도록 안내합니다.
- 카드의 색상 코드 글자를 잘못 읽거나 읽지 못하면 색 견본의 색으로 확인하여, 대만 현재 클라이언트에서 카드 배치 인식 중 멈추던 문제를 수정했습니다.
- 확인에 실패하면 카드마다 이유를 표시합니다. 게임 창이 다른 창에 가려지거나 글자 인식 시간 초과가 이어지면 제한 시간을 기다리지 않고 일찍 끝냅니다.
- "사용 불가" 이유를 창, 입력, 프로세스 변경, 화면 배율 등으로 나누어 표시하고, 게임 입력이 보조 기능에 넘어간 경우도 따로 안내합니다.
- 프로그램 폴더 경로에 중국어가 있어도 색상 코드를 읽을 수 있습니다. 느린 PC에서는 실제 소요 시간에 맞춰 인식 제한 시간을 늘리고, 시간 초과 시 한 번 다시 시도합니다. 읽기 실패 후 리소스가 해제되지 않던 문제도 수정했습니다.
- 스크린샷 검색이 재시도를 기다리는 동안 이전 측정값을 현재 색으로 표시하지 않으며, 끝날 때는 "이전 실측 (현재 미확인)"으로 표시합니다. 오버레이의 남은 시간도 정확해졌습니다.
- 검색 중 메인 창이 게임 화면을 덮어도 스크린샷에 찍히지 않습니다(Windows 10 2004 이상).
- 함께 제공되는 글자 인식 구성 요소의 버전을 고정하고 의존 라이브러리 라이선스를 포함했습니다. 미디어 기능 팩이 없는 Windows N/KN 에디션에서는 종료하지 않고 설치 방법을 표시합니다.
- 상단에 "개발자 후원" 항목을 추가했습니다. 상단 버튼은 넓은 창에서는 한 줄로 놓이고, 창이 좁거나 글자가 긴 언어에서는 두 번째 줄로 함께 옮겨집니다.

**설치 및 업데이트**

- 첫 설치: `ColorStudio-v0.5.1-Windows-x64.zip` 전체를 풀고 `ColorStudio.exe`를 실행하세요.
- 기존 사용자: 업데이트 확인·다운로드 후 설치하고 재시작하세요. 수동 업그레이드에서는 실제 사용 중인 `data`를 보관하세요.
- 릴리스의 `blob-` 파일은 업데이트 프로그램용이므로 직접 다운로드할 필요가 없습니다. [업데이트 안내](automatic-updates.ko.md)
