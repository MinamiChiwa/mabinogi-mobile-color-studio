# 测试指南

自动测试只覆盖**不需要游戏**就能确定对错的行为契约，整套通常在几十秒内完成，耗时随环境与冷启动情况变化。寻色效果只能在游戏里实测，不用自动测试冒充。

## 运行

```powershell
python -m pip install -r requirements.txt pytest pefile==2024.8.26
python -m pytest                                   # 全部
python -m pytest tests/test_qt_app.py              # 一个文件
python -m pytest -k mirror                         # 按名称筛选
```

Qt 测试在 `offscreen` 模式下运行，不会弹出窗口、不注册全局热键、不读写 `work/studio/data`。推送和 Pull Request 由 GitHub Actions（`.github/workflows/tests.yml`）在 Windows 上运行同一命令。

## 覆盖范围

| 文件 | 守住的契约 |
| --- | --- |
| `tests/test_build_adaptation.py` | 台韩兼容地址发现、结构契约与当前会话验证，不等于新客户端实机验收 |
| `tests/test_screenshot_convergence.py`、`test_session_retention.py` | 分段缩放、短预算、无响应与恢复停滞；最近 10 次完成会话保留及活跃保护 |
| `tests/test_local_package_delivery.py` | 新包替换时的旧生成物清理、个人记录保留、文件冲突和修改文件保护 |
| `tests/test_rules_and_profile.py` | 卡片设置 → 送进引擎的规则字典；方案文件读写、旧格式迁移与非法输入 |
| `tests/test_update_transport.py` | 镜像优先、失败自动直连 GitHub 并在一段时间内保持直连；API 不走镜像；镜像返回的损坏文件改从 GitHub 重下；篡改的清单被拒绝 |
| `tests/test_update_assets.py` | 发布资产只有签名清单与 blob；校验能发现被改动的 blob；增量下载量统计 |
| `tests/test_qt_app.py` | 全部 QML 可编译、主窗口无告警；顶栏按钮宽屏排成一行、窄屏换行且不压住环境栏；寻色中关闭先停止再退出；空闲关闭保存设置；更新后首次启动等待提交、回滚时退出；安装更新时退出；顶栏可打开完整更新对话框 |
| `tests/test_ui_translations.py` | QML 固定文案在英、日、韩界面都有翻译，不残留中文 |
| `tests/test_qt_search_surface.py`、`test_qt_color_input.py` | 浮窗按钮、拖动、透明度、读秒与关闭；色码输入绑定、吸管前台切换及失败收尾 |
| `tests/test_discovery_repair.py`、`test_qt_bundle.py` | 内存扫描遇到瞬态故障时继续；打包时识别不兼容的 ICU DLL，缺少兼容依赖时拒绝交付 |
| `tests/test_destination_recovery.py`、`test_screenshot_trial_budget.py` | 多区域落点纠偏保持联合目标；每次微调计入反馈与返回成本 |
| `tests/test_unity_layout.py` | 未登记的 UnityPlayer 只凭 Unity 自己的 icall 实现定位：四种 icall 表排布与歧义、两种 Screen 全局写法、视口证据缺失或不一致、读取所用偏移逐项改错都指出是哪一项；布局契约允许引用类型新增字段、值类型与接口须完全一致，手势类只核对读取器用到的字段，核对失败写明变化的字段；本机有台服客户端时（`COLOR_STUDIO_TEST_TW_CLIENT` 指向 `appdata`）整套文件能解析出适配器 |
| `tests/test_native_scope.py` | 已有对照答案的 UnityPlayer（登记的 2021.3.51 与台服 2026-12-16 起的 2022.3.76）定位出记录的偏移、定位失败给出原因；分辨率缩放按视口换算色板与鼠标坐标；输入辅助与渲染尺寸各有原因；截图寻色等待重试到期后把本轮读数显示为上次实测 |
| `tests/test_native_verification.py` | 精准寻色色码文字读错时按色块核对（须另有一卡文字一致），色块偏差、全部只靠色块不放行；核对未通过与准备后的检查各自给出原因与做法 |
| `tests/test_runtime_dependencies.py` | 随包 Tesseract 必须与 `release/tesseract-lock.json` 的文件、长度与哈希完全一致，每个上游包的许可文本与锁定一致后才复制；Windows N/KN 缺媒体功能包时与其他 OpenCV 故障区分，并按保存的语言说明 |
| `tests/test_engine_reliability.py` | OCR 在自身目录运行并相对加载识别数据，按预热耗时放宽时限，超时重试一次并与空结果分开计数，路径与过慢各有原因；精准规划缓存不超预算；读取游戏进程的准备失败时关闭句柄 |

## 写新测试

- **测玩家能遇到的行为、失败恢复和数据契约**。不要为“源码里出现某句话”“某个私有变量存在”写测试；不要为了变绿删除失败用例。
- 先找对应的现有文件追加用例；只有出现新的契约领域才新建文件。修 bug 时先写一个能复现它的失败用例。
- 网络、更新助手、游戏窗口一律用假对象替代（参照 `test_update_transport.py` 的 `Transport`、`test_qt_app.py` 的 `FakeRunner`）。测试不得访问网络、移动鼠标或操作游戏。
- 共享夹具在 `tests/conftest.py`：`qapp`（Qt 应用）、`data_dir`（隔离的数据目录）、`wait_until`（驱动事件循环直到条件成立）。测试用签名密钥在 `tests/signing.py`，只用于测试，从不进入发布包。
- 单个测试应在 1 秒内结束。需要真实桌面、真实游戏或打包产物的检查放到下方手动清单，不放进自动测试。

## 不在自动测试里的检查

| 场景 | 做法 |
| --- | --- |
| 寻色效果、耗时、4K 表现 | 在游戏内分别实测截图寻色与精准寻色，如实记录未测项 |
| 精准寻色在当前台服客户端的放行 | 用当前台服客户端开始精准寻色，确认能通过首次截图核对并开始调整；未通过时记录界面显示的原因与运行目录的 `*.verification.json` |
| Windows N/KN 版启动 | 在未安装媒体功能包的 Windows N/KN 上打开程序，确认弹出安装“媒体功能包”的说明并退出；安装并重启后正常打开 |
| 分辨率缩放下的精准寻色 | 游戏改为全屏低分辨率或开启分辨率缩放后开始精准寻色，确认色板定位与拖动位置正确；不能换算时界面提示改为窗口化 |
| 寻色时主窗口压住游戏 | 寻色期间把主窗口拖到游戏画面上，确认截图寻色不受影响、录屏里看不到主窗口；移开或结束后主窗口恢复可截取 |
| 中文路径与慢电脑的色码识别 | 把程序文件夹放进含中文的路径、或在负载较高的电脑上开始寻色，确认色码能读出；读不出时界面提示移到纯英文路径 |
| 打包内容 | `python scripts/verify_release.py <包目录> --json <报告>`：字节码与源码一致、QML 完整、未打入 Tk 与个人数据 |
| 更新资产 | `python scripts/verify_update_assets.py <资产目录> --package <包目录> --public-keys <公钥JSON>` |
| 真实升级演练 | `python scripts/smoke_frozen_update.py --old-package <旧版包> --assets <新版资产> --keys <对应公钥JSON> --out <空目录>`：在隔离目录完成一次冻结程序升级，覆盖健康检查与首次启动确认；正式资产使用生产公钥 |

发布流程见[发布指南](docs/development/release-tooling.md)。
