---
name: zhaowen-cli
visibility: public
language: Python
stars: 0
forks: 0
last_push: 2026-12-11
category: 工具 / CLI
archived: false
updated: 2026-12-11
---

# zhaowen-cli

> 个人自用 CLI 小工具集：OneNote 读取 / Windows 便签 / 智能体对话管理，子目录独立可用，原仓库历史完整保留

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 0 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-12-11 |
| 话题 | — |
| License | MIT |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/zhaowen-cli |

## 最近一次提交

`c13ea91` 2026-12-11 — refactor(audio-brief): 单文件拆成 6 个模块（纯搬运，逻辑未改） 1645 行的 audio_brief.py 拆成： - prompts.py 所有模型模板（最常改的部分，判

## README 摘录

zhaowen-cli

个人自用的命令行小工具集：每个工具一个子目录，独立可用、独立成篇。

| 工具 | 目录 | 说明 |
| OneNote CLI | [`onenote-cli/`](onenote-cli/) | 命令行读取本地 OneNote 笔记本（只读：`list` / `read` / `search` / `tree` / `info`），Windows + Office Interop |
| winotes-cli | [`winnote-cli/`](winnote-cli/) | Windows 便签的命令行接口（JSON 输出，AI 友好），PyPI 已发布 `winotes-cli` |
| 智能体对话管理 | [`agent-dialog-management/`](agent-dialog-management/) | 统一管理本机 Claude Code / Codex 对话记录：查找、查看、导出与一键恢复会话（含 SKILL.md，可作 skill 挂载） |
| 跑步简报 audio-brief | [`audio-brief/`](audio-brief/) | 把当天公众号 AI 文章压成 30 分钟跑步听的中文口播稿（mp3 + 逐字稿 + 邮件），Jev 打分排序、重大新闻保底 |

收录说明

- 2026-10 由 `OneNote-cli`、`winnote-cli`、`agent-dialog_management` 三库合并而成，**各自 git 历史完整保留**（`git log --graph` 可见全部原始提…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
