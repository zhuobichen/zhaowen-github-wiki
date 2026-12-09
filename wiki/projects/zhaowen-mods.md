---
name: zhaowen-mods
visibility: public
language: TypeScript
stars: 0
forks: 0
last_push: 2026-12-08
category: AI / Agent / 插件
archived: false
updated: 2026-12-09
---

# zhaowen-mods

> 给 AI 客户端做的外挂合集（一个仓库两个市场）：Claude Code 3 个 mod（余额/月相/读书窗格）+ Codex 插件（deepseek-balance 移植版）

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | TypeScript |
| ⭐ Star | 0 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-12-08 |
| 话题 | — |
| License | — |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/zhaowen-mods |

## 最近一次提交

`0638489` 2026-12-08 — docs(MODS): 仓库改名后的路径/命令统一为 zhaowen-mods，补 Codex 插件一行 - clone 地址、本地 marketplace 路径、SSH remote 均改为 zha

## README 摘录

zhaowen-mods

给 AI 客户端做的外挂合集——**一个仓库，两个市场**：

- **Claude Code**：3 个 mod（提示行装饰 / 界面改造），以 marketplace 形式分发
- **Codex**：1 个插件（同一批点子的移植版），以 `.agents/plugins` 市场形式分发

> 2026-12-08 由 `zhaowen-claudemod` 改名，并把 `zhaowen-codexplugin` 并入。两个市场的**内部名保留旧名**（原因见文末「命名说明」）。

装：Claude Code

git clone git@github.com:zhuobichen/zhaowen-mods.git

然后在 Claude Code 里（本地那份克隆就是 marketplace 的**源**）：

/plugin marketplace add
/plugin install deepseek-balance --marketplace zhaowen-claudemod
/plugin install moon-band --marketplace zhaowen-claudemod
/plugin install novel-pane --marketplace zhaowen-claudemod

从别的机器装，走 GitHub 也行：`/plugin marketplace add zhuobichen/zhaowen-mods`。
换机器怎么完整复现这套配置，看 [MODS.md](./MODS.md)。

装：Code…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
