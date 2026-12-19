# ColorStudio 0.5.2

## 简体中文

- 精准寻色适配台服 2026-12-16 更新：游戏引擎由 Unity 2021.3.51 升级到 2022.3.76 后，精准寻色提示“游戏引擎已更新”而无法使用，现已修复。
- 今后游戏升级引擎时，工具会从引擎文件中核实所需的读取位置，核实无误即可继续使用，不必等待工具更新；核实不了时仍会停用并提示原因。
- 调整客户端版本核对：游戏新增或移动了工具并不读取的内容时，不再判为“版本不适配”。这是针对韩服新版客户端的修正。
- 版本核对未通过时，记录中写明发生变化的具体项目，便于反馈问题。

**测试情况**

- 韩服：本次对韩服新版客户端的适配未经实机测试，韩服仍在测试中。
- 台服：2026-12-16 更新后的适配，实机依据来自使用同一寻色模块的 Moongate 0.2.6；本版在发布前未单独实机寻色。

**安装与更新**

- 首次安装：下载 `ColorStudio-v0.5.2-Windows-x64.zip`，完整解压后运行 `ColorStudio.exe`。
- 已安装用户：检查更新，下载后安装并重启。手动升级请保留实际使用的 `data` 目录。
- 发布页的 `blob-` 文件供更新器使用，无需手动下载。[更新指南](automatic-updates.md)

## 繁體中文

- 精準尋色適配台服 2026-12-16 更新：遊戲引擎由 Unity 2021.3.51 升級到 2022.3.76 後，精準尋色提示「遊戲引擎已更新」而無法使用，現已修正。
- 日後遊戲升級引擎時，工具會從引擎檔案中核實所需的讀取位置，核實無誤即可繼續使用，不必等待工具更新；無法核實時仍會停用並提示原因。
- 調整客戶端版本核對：遊戲新增或移動了工具並不讀取的內容時，不再判為「版本不適配」。這是針對韓服新版客戶端的修正。
- 版本核對未通過時，紀錄中會寫明發生變化的具體項目，方便回報問題。

**測試情況**

- 韓服：本次對韓服新版客戶端的適配未經實機測試，韓服仍在測試中。
- 台服：2026-12-16 更新後的適配，實機依據來自使用同一尋色模組的 Moongate 0.2.6；本版在發布前未另行實機尋色。

**安裝與更新**

- 首次安裝：下載 `ColorStudio-v0.5.2-Windows-x64.zip`，完整解壓縮後執行 `ColorStudio.exe`。
- 已安裝使用者：檢查更新，下載後安裝並重新啟動。手動升級請保留實際使用的 `data`。
- 發布頁的 `blob-` 檔案由更新程式使用，不必手動下載。[更新指南](automatic-updates.zh-TW.md)

## English

- Precise Search works again after the Taiwan server update of 2026-12-16. The game engine moved from Unity 2021.3.51 to 2022.3.76, and Precise Search stopped with "The game engine was updated".
- When the game upgrades its engine in the future, the tool confirms the locations it reads from the engine files themselves. If they are confirmed, it keeps working without waiting for a tool update; if not, it still stops and shows the reason.
- The client version check no longer reports an unsupported version when the game adds or moves content the tool never reads. This is a fix aimed at the new Korean client.
- When the version check fails, the record now names the items that changed, which makes problems easier to report.

**Testing status**

- Korean server: the fix for the new Korean client has not been tested in the game. Korean support is still in testing.
- Taiwan server: the in-game evidence for the 2026-12-16 update comes from Moongate 0.2.6, which uses the same search module. This version was not separately tested in the game before release.

**Install and update**

- First install: download `ColorStudio-v0.5.2-Windows-x64.zip`, extract the entire archive and run `ColorStudio.exe`.
- Existing users: check for updates, download, then install and restart. For manual upgrades, keep your active `data` directory.
- The updater uses the release's `blob-` files automatically; do not download them manually. [Update guide](automatic-updates.en.md)

## 日本語

- 精密検索が台湾版の 2026-12-16 アップデートに対応しました。ゲームエンジンが Unity 2021.3.51 から 2022.3.76 に上がった後、「ゲームエンジンが更新されました」と表示されて使えなくなる問題を修正しました。
- 今後ゲームのエンジンが上がった場合も、読み取りに必要な位置をエンジンファイルから確認し、確認できればツールの更新を待たずに使えます。確認できない場合はこれまでどおり停止し、理由を表示します。
- クライアントのバージョン確認を調整し、ツールが読み取らない内容がゲーム側で追加・移動されただけでは未対応バージョンと判定しなくなりました。韓国版の新しいクライアント向けの修正です。
- バージョン確認に失敗した場合、変化した項目を記録に残すようにし、問題を報告しやすくしました。

**テスト状況**

- 韓国版：新しいクライアント向けの今回の修正は、実機でテストしていません。韓国版は引き続きテスト中です。
- 台湾版：2026-12-16 アップデート後の対応は、同じ検索モジュールを使う Moongate 0.2.6 での実機確認に基づいています。このバージョン単体では公開前に実機検索を行っていません。

**インストール・更新方法**

- 初回インストール：`ColorStudio-v0.5.2-Windows-x64.zip` をすべて展開し、`ColorStudio.exe` を実行してください。
- インストール済みの場合：更新を確認・ダウンロードし、インストールして再起動します。手動更新では使用中の `data` を保持してください。
- 公開ファイルの `blob-` は更新プログラム用のため、手動ダウンロードは不要です。[更新ガイド](automatic-updates.ja.md)

## 한국어

- 정밀 검색이 대만 서버 2026-12-16 업데이트에 대응합니다. 게임 엔진이 Unity 2021.3.51에서 2022.3.76으로 올라간 뒤 "게임 엔진이 업데이트되었습니다"가 표시되며 사용할 수 없던 문제를 수정했습니다.
- 앞으로 게임이 엔진을 올리더라도 읽기에 필요한 위치를 엔진 파일에서 직접 확인하며, 확인되면 도구 업데이트를 기다리지 않고 계속 사용할 수 있습니다. 확인할 수 없으면 이전처럼 중지하고 이유를 표시합니다.
- 클라이언트 버전 확인을 조정하여, 도구가 읽지 않는 내용이 게임에서 추가되거나 옮겨진 것만으로는 버전 미지원으로 판정하지 않습니다. 한국 서버의 새 클라이언트를 위한 수정입니다.
- 버전 확인에 실패하면 바뀐 항목을 기록에 남겨 문제를 알리기 쉽게 했습니다.

**테스트 상황**

- 한국 서버: 새 클라이언트에 대한 이번 수정은 실제 게임에서 테스트하지 못했습니다. 한국 서버는 계속 테스트 중입니다.
- 대만 서버: 2026-12-16 업데이트 이후의 대응은 같은 검색 모듈을 쓰는 Moongate 0.2.6의 실제 게임 확인을 근거로 합니다. 이 버전 자체로는 공개 전에 실제 게임 검색을 하지 않았습니다.

**설치 및 업데이트**

- 첫 설치: `ColorStudio-v0.5.2-Windows-x64.zip` 전체를 풀고 `ColorStudio.exe`를 실행하세요.
- 기존 사용자: 업데이트 확인·다운로드 후 설치하고 재시작하세요. 수동 업그레이드에서는 실제 사용 중인 `data`를 보관하세요.
- 릴리스의 `blob-` 파일은 업데이트 프로그램용이므로 직접 다운로드할 필요가 없습니다. [업데이트 안내](automatic-updates.ko.md)
