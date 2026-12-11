---
name: zhaowen-apps
visibility: public
language: Java
stars: 1
forks: 0
last_push: 2026-12-09
category: 工具 / CLI
archived: false
updated: 2026-12-11
---

# zhaowen-apps

> 自用的 App 与桌面软件合集。目前两个 Android App：MapMate（高德地图 + DeepSeek Agent，骑行导航）与 卷灵（拍试卷 → 本机解析 → 答案回传手机）。Java · Material3

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Java |
| ⭐ Star | 1 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-12-09 |
| 话题 | — |
| License | — |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/zhaowen-apps |

## 最近一次提交

`0f389d1` 2026-12-09 — docs(zhaowen-app): 上游需求评审稿与维护者实施规格；设计稿同步「不提 issue/PR」流程 新增 docs/weflow-cli-requirements-review.md（R1

## README 摘录

App 与软件

自用的 App 与桌面软件合集。每个作品一个子目录，各自独立构建——不限平台，Android、桌面、Web 都可以放这里。目前是两个 Android App。

| App | 说明 | 技术栈 | 状态 |
| [MapMate](MapMate/) | 会说话的手机地图：高德地图 + DeepSeek Agent，主打骑行导航与记录 | Java · Material3 · 高德 SDK 10.0 · DeepSeek API | 自用可用 |
| [卷灵 / JuanLing](VideoQuiz/) | 拍试卷录像或照片 → 交给自己的电脑识别解题 → 答案直接回传手机（默认 txt） | Java · Material3 · 本地 DSH 桥接 · CUDA OCR · 判定模型 | v4.5 |

下载

APK 在 [Releases](https://github.com/zhuobichen/zhaowen-apps/releases) 页面。

> **卷灵只装 APK 不能用**：真正读题、解题都在你自己的电脑上跑，手机只是遥控器。
> 电脑端需要 Node.js + DSH + supervisor 插件 + 桥接服务（含常驻 CUDA OCR）。
> 完整部署步骤与自检脚本见 [VideoQuiz/bridge/README.md](VideoQuiz/bridge/README.md)。
> v4.5 起界面按「原生精修（Things 3 式）」重做：纯白 + 近黑 + 一个蓝、圆形勾选框、
> 缩进发丝线、浮起任务卡。结果默认只出…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
