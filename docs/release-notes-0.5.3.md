# ColorStudio 0.5.3

## 简体中文

- 修复游戏界面元素较多时，精准寻色持续无法读取色板位置、须重启游戏才能恢复的问题，适用于台服与韩服。
- 读取色板位置时如遇游戏画面瞬时变动，改为自动重新读取，不再中断本次寻色；持续变动时仍会停止，重新读取期间不发送任何操作。
- 无法读取色板位置时，提示改为“未能读取色板位置”，并在诊断记录中写明具体原因。

**测试情况**

- 以上修复依据代码分析与用户反馈完成，尚未在出现问题的设备上验证；韩服未经实机测试，仍在测试中。
- 台服：同样的修复已随 Moongate 0.2.7 与 0.2.8 发布；本版在发布前未单独实机寻色。如仍出现上述问题，请附诊断记录反馈。

**贡献致谢**

- 感谢 **@Freedeld** 在 [PR #29](https://github.com/MinamiChiwa/mabinogi-mobile-color-studio/pull/29) 中定位并修复读取位置时的瞬时变动问题。

**安装与更新**

- 首次安装：下载 `ColorStudio-v0.5.3-Windows-x64.zip`，完整解压后运行 `ColorStudio.exe`。
- 已安装用户：检查更新，下载后安装并重启。手动升级请保留实际使用的 `data` 目录。
- 发布页的 `blob-` 文件供更新器使用，无需手动下载。[更新指南](automatic-updates.md)

## 繁體中文

- 修正遊戲介面元素較多時，精準尋色持續無法讀取色板位置、須重新啟動遊戲才能恢復的問題，適用於台服與韓服。
- 讀取色板位置時如遇遊戲畫面瞬間變動，改為自動重新讀取，不再中斷本次尋色；持續變動時仍會停止，重新讀取期間不送出任何操作。
- 無法讀取色板位置時，提示改為「未能讀取色板位置」，並在診斷紀錄中寫明具體原因。

**測試情況**

- 以上修正依據程式碼分析與使用者回報完成，尚未在出現問題的裝置上驗證；韓服未經實機測試，仍在測試中。
- 台服：同樣的修正已隨 Moongate 0.2.7 與 0.2.8 發布；本版在發布前未另行實機尋色。如仍出現上述問題，請附診斷紀錄回報。

**貢獻致謝**

- 感謝 **@Freedeld** 在 [PR #29](https://github.com/MinamiChiwa/mabinogi-mobile-color-studio/pull/29) 中找出並修正讀取位置時的瞬間變動問題。

**安裝與更新**

- 首次安裝：下載 `ColorStudio-v0.5.3-Windows-x64.zip`，完整解壓縮後執行 `ColorStudio.exe`。
- 已安裝使用者：檢查更新，下載後安裝並重新啟動。手動升級請保留實際使用的 `data`。
- 發布頁的 `blob-` 檔案由更新程式使用，不必手動下載。[更新指南](automatic-updates.zh-TW.md)

## English

- Fixed Precise Search repeatedly failing to read the palette position when the game had many interface elements on screen, which previously required restarting the game. Applies to the Taiwan and Korean servers.
- When the game screen changes for a moment while the palette position is being read, the tool now reads it again instead of ending the search. If the changes continue, it still stops. No input is sent while it reads again.
- When the palette position cannot be read, the message is now "Could not read the palette position", and the diagnostic record states the exact cause.

**Testing status**

- These fixes are based on code analysis and user reports. They have not been verified on an affected computer, and nothing was tested in the game on the Korean server, which is still in testing.
- Taiwan server: the same fixes were released in Moongate 0.2.7 and 0.2.8. This version was not separately tested in the game before release. If the problem still occurs, please report it with the diagnostic record.

**Contributors**

- Thanks to **@Freedeld** for finding and fixing the momentary-change failure in [PR #29](https://github.com/MinamiChiwa/mabinogi-mobile-color-studio/pull/29).

**Install and update**

- First install: download `ColorStudio-v0.5.3-Windows-x64.zip`, extract the entire archive and run `ColorStudio.exe`.
- Existing users: check for updates, download, then install and restart. For manual upgrades, keep your active `data` directory.
- The updater uses the release's `blob-` files automatically; do not download them manually. [Update guide](automatic-updates.en.md)

## 日本語

- ゲーム画面の要素が多いときに、精密検索がパレットの位置を読み取れない状態が続き、ゲームを再起動するまで回復しない問題を修正しました。台湾版と韓国版の両方が対象です。
- パレットの位置を読み取る途中でゲーム画面が一瞬変化した場合、検索を中断せず自動で読み直すようにしました。変化が続く場合はこれまでどおり停止します。読み直しの間は操作を送信しません。
- パレットの位置を読み取れない場合の表示を「パレットの位置を読み取れません」に改め、詳しい原因を診断記録に残すようにしました。

**テスト状況**

- 今回の修正はコードの分析とユーザーの報告に基づくもので、問題が発生した環境での確認は行っていません。韓国版は実機でテストしておらず、引き続きテスト中です。
- 台湾版：同じ修正は Moongate 0.2.7 と 0.2.8 で公開済みです。このバージョン単体では公開前に実機検索を行っていません。問題が続く場合は、診断記録を添えてご報告ください。

**貢献者への謝辞**

- [PR #29](https://github.com/MinamiChiwa/mabinogi-mobile-color-studio/pull/29) で読み取り中の一瞬の変化による失敗を特定し、修正した **@Freedeld** さんに感謝します。

**インストール・更新方法**

- 初回インストール：`ColorStudio-v0.5.3-Windows-x64.zip` をすべて展開し、`ColorStudio.exe` を実行してください。
- インストール済みの場合：更新を確認・ダウンロードし、インストールして再起動します。手動更新では使用中の `data` を保持してください。
- 公開ファイルの `blob-` は更新プログラム用のため、手動ダウンロードは不要です。[更新ガイド](automatic-updates.ja.md)

## 한국어

- 게임 화면에 요소가 많을 때 정밀 검색이 팔레트 위치를 계속 읽지 못하고 게임을 다시 시작해야만 복구되던 문제를 수정했습니다. 대만 서버와 한국 서버 모두에 적용됩니다.
- 팔레트 위치를 읽는 동안 게임 화면이 순간적으로 바뀌면 검색을 중단하지 않고 자동으로 다시 읽습니다. 변화가 계속되면 이전처럼 중지합니다. 다시 읽는 동안에는 조작을 보내지 않습니다.
- 팔레트 위치를 읽지 못하면 "팔레트 위치를 읽지 못했습니다"로 표시하고, 자세한 원인을 진단 기록에 남깁니다.

**테스트 상황**

- 이번 수정은 코드 분석과 사용자 제보를 바탕으로 했으며, 문제가 발생한 컴퓨터에서 확인하지는 못했습니다. 한국 서버는 실제 게임에서 테스트하지 못했으며 계속 테스트 중입니다.
- 대만 서버: 같은 수정이 Moongate 0.2.7과 0.2.8에 포함되어 배포되었습니다. 이 버전 자체로는 공개 전에 실제 게임 검색을 하지 않았습니다. 문제가 계속되면 진단 기록과 함께 알려 주세요.

**기여자 감사**

- [PR #29](https://github.com/MinamiChiwa/mabinogi-mobile-color-studio/pull/29)에서 읽는 도중의 순간적인 변화로 생기는 실패를 찾아 수정한 **@Freedeld** 님께 감사드립니다.

**설치 및 업데이트**

- 첫 설치: `ColorStudio-v0.5.3-Windows-x64.zip` 전체를 풀고 `ColorStudio.exe`를 실행하세요.
- 기존 사용자: 업데이트 확인·다운로드 후 설치하고 재시작하세요. 수동 업그레이드에서는 실제 사용 중인 `data`를 보관하세요.
- 릴리스의 `blob-` 파일은 업데이트 프로그램용이므로 직접 다운로드할 필요가 없습니다. [업데이트 안내](automatic-updates.ko.md)
