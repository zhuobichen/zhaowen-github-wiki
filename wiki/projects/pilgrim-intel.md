---
name: pilgrim-intel
visibility: public
language: Python
stars: 0
forks: 0
last_push: 2026-12-04
category: AI / Agent / 插件
archived: false
updated: 2026-12-07
---

# pilgrim-intel

> 统一 AI 情报聚合系统：多信源抓取、AI 摘要与 MCP 可查询

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 0 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-12-04 |
| 话题 | ai-summary, information-aggregation, intelligence, mcp, rss |
| License | MIT |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/pilgrim-intel |

## 最近一次提交

`8187deb` 2026-12-04 — feat(community): 把 GameHub 剩余客户端收成社区搜索小工具 - 新增 pilgrim/community.py：小黑盒 / B站 / TapTap / NGA 跨平台关键词查询

## README 摘录

Pilgrim Intel 🕊️ v2.0

统一 AI 情报聚合系统 — 多信源抓取 → SQLite 持久化 → AI 摘要 → 多推送 → MCP 可查询。

🏗️ 架构

feeds.yaml (5 个 feed 配置；其中 shenlun 为独立邮件频道)
run.py  ──►  pilgrim/engine.py  ──►  pilgrim/storage.py (SQLite + FTS5)
统一Runner    fetch→dedup→AI→push       pilgrim/server.py
(MCP + HTTP 反馈)

📦 快速开始

pip install -r requirements.txt
cp .env.example .env  # 填入 DEEPSEEK_API_KEY + 邮箱配置

运行所有 feed
python run.py

运行单个 feed
python run.py run --feed gamehub

搜索已存储内容
python run.py search "AI 新闻"

查看统计
python run.py stats

按关键词跨平台查游戏社区讨论（小黑盒 / B站 / TapTap / NGA）
python run.py community "GTA6"

启动 MCP + 反馈服务器
python run.py serve

社区搜索工具

`pilgrim/community.py` 是从已归档的 GameHub 仓库并过来的多平台客户端，裁成无依赖单文件
（只用 httpx，不依赖 FastAP…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
