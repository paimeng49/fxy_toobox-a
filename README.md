# FxyToolbox 扶小鹰工具箱

> 面向学习机与自用设备的一键刷机工具箱
> 作者：派 蒙~ | 邮箱：fdggydh@outlook.com
> **本工具永久免费，请勿用于商业用途。**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)
![License](https://img.shields.io/badge/License-Free-green)

---

## 目录

- [项目简介](#项目简介)
- [功能特性](#功能特性)
- [系统要求](#系统要求)
- [快速开始](#快速开始)
- [构建 EXE 指南](#构建-exe-指南)
- [使用指南](#使用指南)
- [项目结构](#项目结构)
- [常见问题](#常见问题)
- [第三方工具与来源](#第三方工具与来源)
- [AIGC 声明](#aigc-声明)
- [注意事项](#注意事项)
- [免责声明](#免责声明)

---

## 项目简介

FxyToolbox（扶小鹰工具箱）是一款面向学习机（扶小鹰、家教机等）与自用设备的刷机工具箱，覆盖 **解锁 Bootloader → 刷入 GSI → 修复救砖** 的完整流程，支持联发科（MTK）与展讯（SPD）两大平台。

界面基于 CustomTkinter 构建，全中文、带实时日志与进度提示，尽量把「命令行刷机」压缩成「点几下按钮」。

> 本项目仅供个人对自己的合法设备进行技术研究与维护，首次启动会弹出使用声明，请确认设备来源合法后再继续。

---

## 功能特性

### 多平台支持

- **联发科（MTK）**：G12NL 专用解锁（修改版工具）、MTK 通用解锁、MTKClient GUI
- **展讯（SPD）**：强解（CVE-2022-38694）、公钥解锁、分区读写备份、FDL2 引导

### 一键刷机

选择解锁方案 + 选择 GSI 镜像 → 自动完成下载、解锁、切换 fastbootd、刷写、擦除、重启全流程。刷机过程输出完整日志。

### Fastboot / ADB 工具

- 分区表读取与可视化
- 分区刷写、擦除、格式化
- Userdata 擦除
- APK 批量安装
- 设备重启（系统 / Bootloader / Recovery / Fastbootd）
- 实时进度显示

### 其他功能

- **驱动一键安装**：展讯 / 瑞芯微 INF 驱动、OPLUS ADB/Fastboot 驱动全家桶、UsbDk、Python、绿色 MSVC，静默安装 + 真实校验 + 已装项跳过
- **自定义命令**：基于 mono-term 的内嵌终端，可直接执行 adb / fastboot / spd_dump / mtk 命令，支持 ↑↓ 历史记录；未安装 mono-term 时自动回退为「输入框 + 日志」模式
- **实用网站**：聚合 GSI 镜像、ROM 解包、刷机百科等常用站点
- **多镜像源切换**：内置 GitHub 加速镜像，国内下载更快
- **日志系统**：单文件 10MB 自动轮转，最多保留 20 个
- **使用声明弹窗**：启动时确认设备来源与授权，可一键退出

### 彩蛋

- 启动音乐（可替换 `bgm.mp3`）
- 启动画面（可替换 `splash.jpg`）
- 随机副标题（可编辑 `subtitle.txt`）
- 愚人节特别彩蛋（可用启动参数直接触发）
- 植物大战僵尸小游戏

---

## 系统要求

| 项目 | 要求 |
| :--- | :--- |
| 操作系统 | Windows 10 / 11（64 位） |
| Python（源码运行 / 自行打包） | 3.10 及以上，推荐 3.12 – 3.14 |
| 数据线 | 建议原装或质量可靠的数据线 |
| USB 接口 | 建议使用主板后置 USB 接口 |
| 权限 | 驱动安装、部分刷写操作需要管理员权限 |

---

## 快速开始

### 方式一：源码运行（开发者）

```bash
git clone https://github.com/paimeng49/fxy_toobox-a.git
cd fxy_toobox-a
pip install -r requirements.txt
python main.py
```

若不想用 `requirements.txt`，最少需要：

```bash
pip install customtkinter requests py7zr just_playback pillow CTkFileDialog-plus mono-term
```

> `CTkFileDialog-plus` 为可选依赖，未安装会自动使用系统原生文件对话框。
> `mono-term` 用于「自定义命令」的内嵌终端，Windows 下会自动带上 `pywinpty`；未安装则回退为简易命令框。

### 方式二：直接使用预编译版（普通用户）

下载 Release 中的压缩包，解压后保持 `FxyToolbox.exe` 与 `tools/` 同级，双击 exe 即可，无需安装 Python。

首次使用请先在「综合」页点击「一键安装全部驱动」。

### 准备工具目录

`tools/` 目录存放刷机所需的二进制工具，**不随源码或 exe 分发**，需自行准备（或从 Release 附件获取）：

```
tools/
├── platform-tools/                 # Google ADB / Fastboot
├── spd_dump/                       # 展讯 spd_dump（含 CVE 强解所需文件）
├── mtkclient-main/                 # MTKClient 原版
├── mtkclient-G12NL-UnlockTools/    # G12NL 修改版解锁工具
├── 公钥解锁/                       # 展讯公钥解锁脚本
├── 支持库及驱动/                   # 驱动安装包
└── Scrcpy/                         # Scrcpy 投屏工具（可选）
```

> 工具来源见 [第三方工具与来源](#第三方工具与来源)。

---

## 构建 EXE 指南

### 1. 准备环境

- 安装 64 位 Python 3.10+（安装时勾选 `Add Python to PATH`）
- 建议使用干净的虚拟环境：

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
pip install pyinstaller
```

如需驱动安装的「弹窗自动点击」兜底能力，可额外安装（可选）：

```bash
pip install pywinauto psutil
```

### 3. 确认资源文件

以下文件需位于项目根目录（缺失时打包脚本会跳过，不影响启动）：

| 文件 | 用途 | 是否必需 |
| :--- | :--- | :--- |
| `app_icon.ico` | 程序图标 | 建议保留 |
| `splash.jpg` | 启动画面 | 可选 |
| `bgm.mp3` | 启动音乐 | 可选 |
| `subtitle.txt` | 随机副标题 | 可选 |
| `pvz.png` | 小游戏预览图 | 可选 |

### 4. 执行打包

```bash
pyinstaller 扶小鹰工具箱打包.spec
```

或直接双击：

```bat
打包.bat
```

> 打包脚本中 `tools/` 已设置为外置（不打进 exe），只把资源文件与第三方库打进包内。
> `mono` 与 `winpty` 已通过 `collect_all` 收集，打包后内嵌终端可正常工作。

### 5. 产物与分发

```
dist/
└── FxyToolbox.exe      # 单文件 exe（无控制台窗口）
```

分发时保持如下结构：

```
FxyToolbox/
├── FxyToolbox.exe
└── tools/              # 必须与 exe 同级
    ├── platform-tools/
    ├── spd_dump/
    ├── mtkclient-main/
    ├── mtkclient-G12NL-UnlockTools/
    ├── 公钥解锁/
    └── 支持库及驱动/
```

### 6. 构建常见问题

| 现象 | 原因与处理 |
| :--- | :--- |
| 打包时报 `ModuleNotFoundError: mono` / `winpty` | 未安装 `mono-term`，或 `collect_all` 失败。先 `pip install mono-term`，确认能 `python -c "import mono, winpty"` |
| 打包后「自定义命令」变成简易输入框 | `winpty` 未被收集，检查 spec 中 `third_party_libs` 是否包含 `mono`、`winpty` |
| 运行 exe 提示缺少 `.dll` | 打包环境与运行环境位数不一致（必须是 64 位），或 VC 运行库缺失 |
| 杀毒软件报毒 / 拦截 | PyInstaller 单文件程序的常见误报，添加信任或改用目录模式（去掉 spec 中的单文件合并） |
| exe 体积过大 | 可在 spec 中启用 `upx=True`（需自行安装 UPX），或裁剪未使用的可选依赖 |
| 启动即闪退 | 在命令行运行 `dist\FxyToolbox.exe` 查看报错；常见为资源文件缺失或 `tools/` 路径不对 |

---

## 使用指南

### 1. 同意使用声明

首次启动会弹出使用声明：确认设备来源合法（官方购买或二手平台合法购入均可）、已获设备所有人授权、了解刷机风险。勾选同意后可继续，不同意将直接退出。

### 2. 安装驱动

打开工具箱 →「综合」页 → 点击「一键安装全部驱动」，依次完成：

1. 展讯 / 瑞芯微 INF 驱动（pnputil 静默安装）
2. OPLUS ADB / Fastboot / 高通 / 联发科 驱动
3. UsbDk 虚拟 USB 驱动
4. Python 运行环境
5. 绿色版 MSVC 工具链（最后一步，需联网下载，耗时较长）

已安装项自动跳过，每项完成后会做真实校验，失败自动重试一次。非管理员运行时，会询问是否以管理员身份重启。

### 3. 选择镜像源

「综合」页右侧选择 GitHub 加速镜像（如 `gh.gitwarp.top`、`gh-proxy.org`），点击「确认切换镜像源」。

### 4. 解锁 Bootloader

进入「解锁 Bootloader」页，选择方案后点击执行：

| 方案 | 适用平台 | 说明 |
| :--- | :--- | :--- |
| MTK-G12NL 解锁 | 联发科 G12NL | 修改版 mtkclient 解锁（`seccfg write failure` / `Wrong length` 为已知假报错） |
| MTK 通用解锁 | 联发科通用 | mtkclient 原版解锁流程 |
| 展讯强解 | 展讯 T606 / T616 / T610 / T618 | CVE-2022-38694 强制解锁，含修复流程 |
| 展讯公钥解锁 | 展讯通用 | 可选是否「踢 fastboot」；获取 identifier_token → 手动粘贴 → 生成 signature → 解锁 |

**展讯公钥解锁流程说明**

1. 询问是否执行「踢 fastboot」：
   - 选「是」：发送引导进入 FDL2 → `reboot-fastboot` → `fastboot reboot bootloader`
   - 选「否」：跳过，直接进入下一步（需设备已手动进入 Fastboot）
2. 执行 `1-获取identifier_token.bat`，设备会输出解锁码
3. 弹窗粘贴拿到的 identifier_token
4. 用该值执行 `2-生成signature.bat` 生成解锁令牌
5. 执行 `3-解锁BL.bat` 完成解锁，最后自动 `fastboot reboot`

### 5. 一键刷机

1. 选择解锁方案
2. 选择 GSI 镜像（内置 Android 11 / 12 / 13 预设，或手动选择本地 `system.img`）
3. 点击「开始刷机」，按提示操作

流程：

```
选择方案 → 下载 GSI → 解锁 BL → 校验解锁状态 → 切换 fastbootd
→ 刷 vbmeta → 刷 GSI → 重启 Bootloader → 擦 userdata → 重启开机
```

### 6. 自定义命令

「自定义命令」页为内嵌终端，已自动注入 `platform-tools`、`spd_dump`、`mtkclient` 等工具路径，可直接输入命令，支持 ↑↓ 调用历史。可新建多个终端、清屏。

---

## 项目结构

```
FxyToolbox/
├── main.py                     # 程序入口
├── config/
│   ├── settings.py             # 全局设置（路径、镜像源、工具目录）
│   └── constants.py            # 常量（版本、作者声明、GSI 预设）
├── core/
│   ├── device.py               # 设备检测与命令执行
│   ├── flashing.py             # 统一刷机流程
│   ├── mtk_tools.py            # 联发科工具封装（run_bat / 解锁）
│   ├── spd_tools.py            # 展讯工具封装（FDL2 / 分区读写）
│   ├── gsi_download.py         # GSI 下载与解压
│   ├── driver_installer/       # 驱动一键安装（core / automator / msvc）
│   ├── error_watchdog.py       # 错误看门狗
│   ├── logger.py               # 日志系统
│   ├── easter_eggs.py          # 彩蛋
│   ├── custom_cmd.py           # 自定义命令（无 mono 时的回退实现）
│   └── game_download.py        # 小游戏下载
├── gui/
│   ├── main_window.py          # 主窗口 + 使用声明弹窗
│   ├── dialogs.py              # 跨线程弹窗辅助
│   └── pages/                  # 各功能页面
│       ├── home_page.py        # 综合（驱动安装 / 镜像源）
│       ├── fastboot_page.py    # Fastboot / ADB
│       ├── spd_page.py         # 展讯
│       ├── mtk_page.py         # 联发科
│       ├── unlock_page.py      # 解锁 Bootloader
│       ├── wheelchair_page.py  # 一键刷机
│       ├── custom_cmd_page.py  # 自定义命令（mono-term 终端）
│       └── sites_page.py       # 实用网站
├── tools/                      # 刷机工具（外置，不打包）
├── app_icon.ico / splash.jpg / bgm.mp3 / subtitle.txt
├── requirements.txt            # 依赖清单
├── 扶小鹰工具箱打包.spec       # PyInstaller 打包配置
└── 打包.bat                    # 一键打包脚本
```

---

## 常见问题

### Q：设备无法识别 / 找不到驱动？

先到「综合」页安装驱动。仍不行时：

- 换一根能传数据的线（很多线只能充电）
- 换 USB 接口（优先主板后置）
- 设备管理器查看是否有黄色感叹号
- 展讯设备需进入深刷模式：关机 → 长按音量减不放 → 插入数据线

### Q：G12NL 解锁报 `seccfg write failure` / `Wrong length`？

这是修改版工具的**已知假报错**，实际 BL 已解锁。看到「解锁命令已执行完成」即代表流程结束。

### Q：展讯公钥解锁时提示未检测到 Fastboot 设备？

说明你选了「不踢 fastboot」，但设备还没在 Fastboot 模式。请先手动进入 `fastboot`（或重新执行并选择「踢 fastboot」）。

### Q：展讯强解后黑屏 / 黑砖？

部分机型强解后需要修复。强解完成会询问是否修复；若已跳过，重新进入解锁页再跑一次强解流程。

### Q：下载 GSI 很慢 / 失败？

切换 GitHub 加速镜像，或手动下载后在「一键刷机」页选择本地 `system.img`。

### Q：刷完卡开机动画？

首次开机初始化可能需 5–10 分钟。超过 10 分钟仍未进入：长按电源键 10 秒强制重启；或更换其它 GSI；确认已擦除 userdata。

### Q：bat 输出中文乱码？

工具箱已将 bat 强制运行在 936（GBK）代码页并按 GBK 解码，正常不会再乱码。若仍异常，请确认系统区域设置未被第三方工具篡改。

### Q：会被杀毒软件报毒吗？

PyInstaller 打包程序的常见误报。本工具不含恶意代码，源码可自行审计，可添加信任名单。

---

## 第三方工具与来源

本项目集成了以下开源工具与资源，版权归各自作者所有：

| 工具 / 资源 | 说明 | 来源 |
| :--- | :--- | :--- |
| **mtkclient** | 联发科 BROM / 解锁核心工具 | [bkerler/mtkclient](https://github.com/bkerler/mtkclient) |
| **spd_dump** | 展讯 FDL1/FDL2 读写与强解工具（本项目使用增强分支） | [TomKing062/spd_dump](https://github.com/TomKing062/spd_dump)（上游：[ilyakurdyukov/spd_dump](https://github.com/ilyakurdyukov/spd_dump)） |
| **CVE-2022-38694 UnlockTools** | 展讯强解漏洞利用工具 | [TomKing062/CVE-2022-38694_unlock_bootloader](https://github.com/TomKing062/CVE-2022-38694_unlock_bootloader) |
| **AndyYan's LineageOS GSI** | LineageOS GSI 构建脚本与成品 | 构建：[AndyCGYan/lineage_build_unified](https://github.com/AndyCGYan/lineage_build_unified)；下载：[andyyan-gsi (SourceForge)](https://sourceforge.net/projects/andyyan-gsi/files/) |
| **XiaoleGUN's MikuUI GSI** | MikuUI GSI 构建脚本与成品 | [XiaoleGUN/treble_build_miku](https://github.com/XiaoleGUN/treble_build_miku) |
| **展讯公钥解锁工具** | `tools/公钥解锁` 脚本与思路 | 作者：酷安 **某贼**（酷安主页待补充） |
| **CustomTkinter** | GUI 框架 | [TomSchimansky/CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) |
| **mono-term** | 内嵌终端组件 | PyPI：`mono-term` |
| **platform-tools** | Google ADB / Fastboot | [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools) |

> 若你是上述工具的作者且不希望被收录，请联系作者邮箱，我会在下个版本移除。

---

## AIGC 声明

本项目的部分代码、注释与文档由 **AI 辅助生成**（主要使用 DeepSeek 系列模型与 AI 编程助手），并经作者人工审查、修改与实机验证后发布。

具体说明：

1. **范围**：包括但不限于部分界面代码、工具封装逻辑、README 等文档的初稿与润色。
2. **责任**：AI 生成内容不代表可直接用于生产环境。涉及刷机、解锁、分区写入等高风险操作，均由作者在真实设备上测试；但不同机型、不同固件版本仍可能存在差异，请自行评估风险。
3. **版权**：AI 辅助生成部分不主张独立著作权；项目内集成的第三方开源组件，其版权与许可证归原作者所有，详见[第三方工具与来源](#第三方工具与来源)。
4. **透明性**：本项目不隐藏 AI 参与的事实，也不将 AI 生成内容冒充为纯人工原创。若你发现任何由 AI 引入的错误，欢迎提交 issue 或邮件反馈。

---

## 注意事项

1. **刷机会清除数据**：解锁 BL、擦除 userdata 都会清空设备数据，请提前备份
2. **刷写期间不要断线**：中断可能导致设备变砖
3. **电量要求**：建议设备电量 ≥ 30%
4. **不要同时运行多个实例**：多设备并发会导致 adb / fastboot 冲突
5. **保留日志**：出问题时先看程序目录下的日志文件，便于定位
6. **工具目录外置**：`tools/` 需与 exe 同级，缺失会提示找不到工具

---

## 免责声明

本工具仅用于设备所有人对其合法持有的设备进行技术研究、维护与修复。

使用本工具即表示您确认：

1. 您的设备系通过合法途径取得（包括官方渠道购买，以及闲鱼等二手平台合法购入并完成所有权转移的设备），您是设备的合法所有人或合法占有人，或已取得设备所有人的明确授权；
2. 您已充分了解刷机、解锁、擦除分区、写入镜像等操作的风险，包括但不限于无法开机、数据永久丢失、保修失效，相关后果由您自行承担；
3. 您不会将本工具用于侵犯他人财产权、破解他人设备、非法获取或篡改数据，以及任何违反法律法规的用途。

若您无法确认设备来源合法（如设备系盗抢、遗失或来源不明），或设备所有人未同意您为其设备进行刷机，请立即关闭本工具并停止一切操作。

**刷机有风险，开刷需谨慎。**

---

## 致谢

- **bkerler** — mtkclient
- **TomKing062** — spd_dump 增强分支、CVE-2022-38694 解锁工具
- **ilyakurdyukov** — spd_dump 上游
- **AndyYan** — LineageOS GSI
- **XiaoleGUN** — MikuUI GSI
- **酷安 某贼** — 展讯公钥解锁工具
- **群友们** — 提供日志、测试与反馈
- 所有开源项目的贡献者们

---

—— 派 蒙~  2026.12
