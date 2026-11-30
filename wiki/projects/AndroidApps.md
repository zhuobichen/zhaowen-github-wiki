---
name: AndroidApps
visibility: public
language: Java
stars: 1
forks: 0
last_push: 2026-11-30
category: 工具 / CLI
archived: false
updated: 2026-11-30
---

# AndroidApps

> 两个自用 Android App：途灵 TuLing（高德地图 + DeepSeek 骑行导航，内嵌专属 harness）与 卷灵 JuanLing（拍试卷 → 本机 DSH 解析 → 答案回传手机）。Java · Material3

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Java |
| ⭐ Star | 1 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-11-30 |
| 话题 | — |
| License | — |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/AndroidApps |

## 最近一次提交

`0c02148` 2026-11-30 — MapMate v0.3: 按「户外地形工具 Topo Outdoor」重做界面——羊皮纸米底+等高线棕、Barlow Condensed 大读数、橙红轨迹、海拔剖面图、难度色标

## README 摘录

Android Apps

我的安卓应用开发仓库。每个 App 一个子目录，各自独立构建。

| App | 说明 | 技术栈 | 状态 |
| [MapMate](MapMate/) | 会说话的手机地图：高德地图 + DeepSeek Agent，主打骑行导航与记录 | Java · Material3 · 高德 SDK 10.0 · DeepSeek API | 自用可用 |
| [卷灵 / JuanLing](VideoQuiz/) | 拍试卷录像或照片 → 交给自己的电脑识别解题 → 答案直接回传手机（默认 txt） | Java · Material3 · 本地 DSH 桥接 · CUDA OCR · 判定模型 | v4.5 |

下载

APK 在 [Releases](https://github.com/zhuobichen/AndroidApps/releases) 页面。

> **卷灵只装 APK 不能用**：真正读题、解题都在你自己的电脑上跑，手机只是遥控器。
> 电脑端需要 Node.js + DSH + supervisor 插件 + 桥接服务（含常驻 CUDA OCR）。
> 完整部署步骤与自检脚本见 [VideoQuiz/bridge/README.md](VideoQuiz/bridge/README.md)。
> v4.5 起界面按「原生精修（Things 3 式）」重做：纯白 + 近黑 + 一个蓝、圆形勾选框、
> 缩进发丝线、浮起任务卡。结果默认只出 `answers.txt`，PDF 改为按需。
> MapMate 则需要在 App …

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
