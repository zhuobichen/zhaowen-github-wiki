# GitHub 项目 Wiki

> 自动生成，每周刷新。最后更新：2026-12-28 07:39 UTC
> 生成脚本：`scripts/build_wiki.py`｜机器可读数据：`_data.json`

## 总览

| 指标 | 值 |
| --- | --- |
| 仓库总数 | 15 |
| 公开 / 私有 | 15 / 0 |
| 归档 | 0 |
| 总 Star | 355 |
| 总 Fork | 134 |

## 怎么搜

```bash
# 按关键词搜全部项目页（描述、README 摘录、备注都在里面）
grep -ri "关键词" wiki/projects/

# 按语言或可见性筛
grep -l "language: Python" wiki/projects/*.md
grep -l "visibility: private" wiki/projects/*.md
```

## 全量索引（按 Star 降序）

| 项目 | 分类 | 可见 | 语言 | ⭐ | 🍴 | 最近推送 | 一句话 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [weflow-cli](projects/weflow-cli.md) | 微信 / 数据采集 | 公开 | Python | 352 | 134 | 2026-12-27 | 本地优先的微信数据工具与 AI 接入平台：聊天记录、收藏与朋友圈、公众号日报、知… |
| [qchat-cli](projects/qchat-cli.md) | 微信 / 数据采集 | 公开 | TypeScript | 1 | 0 | 2026-11-16 | QQ 聊天记录导出 / 消息监听 / 群管理 / QQ 空间自动化的命令行工具；… |
| [zhaowen-apps](projects/zhaowen-apps.md) | 工具 / CLI | 公开 | Java | 1 | 0 | 2026-12-21 | 自用的 App 与桌面软件合集。目前两个 Android App：MapMate… |
| [zhaowen-mcp](projects/zhaowen-mcp.md) | AI / Agent / 插件 | 公开 | TypeScript | 1 | 0 | 2026-12-05 | 个人自用的 MCP 服务集合（15 个）：中文平台数据（小红书 / B站 / 热… |
| [digital-humanities-narrative](projects/digital-humanities-narrative.md) | AI / Agent / 插件 | 公开 | Python | 0 | 0 | 2026-11-11 | 数字人文叙事 AI 分析引擎：人物关系网络与叙事生成（CLI + Web） |
| [Ember](projects/Ember.md) | AI / Agent / 插件 | 公开 | JavaScript | 0 | 0 | 2026-11-05 | 从聊天记录中用 AI 生成人生纪念碑的数字悼亡工具 |
| [pilgrim-intel](projects/pilgrim-intel.md) | AI / Agent / 插件 | 公开 | Python | 0 | 0 | 2026-12-12 | 统一 AI 情报聚合系统：多信源抓取、AI 摘要与 MCP 可查询 |
| [zhaowen-agent](projects/zhaowen-agent.md) | AI / Agent / 插件 | 公开 | Python | 0 | 0 | 2026-12-08 | 智能体控制经验笔记本：上下文工程、按需 MCP、热重载边界等方法沉淀（存方法不存… |
| [zhaowen-cli](projects/zhaowen-cli.md) | 工具 / CLI | 公开 | Python | 0 | 0 | 2026-12-15 | 个人自用 CLI 小工具集：OneNote 读取 / Windows 便签 / … |
| [zhaowen-dsh](projects/zhaowen-dsh.md) | AI / Agent / 插件 | 公开 | JavaScript | 0 | 0 | 2026-12-17 | DSH 工具集：多 Agent 团队编排插件 @zhuobichen/dsh-t… |
| [zhaowen-github-wiki](projects/zhaowen-github-wiki.md) | 阅读 / 知识库 | 公开 | Python | 0 | 0 | 2026-11-11 | 朝闻的 GitHub 项目索引导航：公开项目按分类 / 语言 / Star 可检… |
| [zhaowen-mods](projects/zhaowen-mods.md) | AI / Agent / 插件 | 公开 | TypeScript | 0 | 0 | 2026-12-08 | 给 AI 客户端做的外挂合集（一个仓库两个市场）：Claude Code 3 个… |
| [zhaowen-otherplugins](projects/zhaowen-otherplugins.md) | AI / Agent / 插件 | 公开 | Python | 0 | 0 | 2026-12-10 | 其他 Zotero/工具类插件合集。目前包含 Collection Tags：在… |
| [zhaowen-skill](projects/zhaowen-skill.md) | AI / Agent / 插件 | 公开 | Python | 0 | 0 | 2026-12-08 | 可复用 Skill 集合（Claude Code / Agent Skill 格… |
| [zhuobichen](projects/zhuobichen.md) | 工具 / CLI | 公开 | JavaScript | 0 | 0 | 2026-12-27 | 👋 My GitHub profile |

## 按分类

### 微信 / 数据采集（2）

- [weflow-cli](projects/weflow-cli.md) — 本地优先的微信数据工具与 AI 接入平台：聊天记录、收藏与朋友圈、公众号日报、知识库、年度报告；CLI + 本地阅读器 + MCP
- [qchat-cli](projects/qchat-cli.md) — QQ 聊天记录导出 / 消息监听 / 群管理 / QQ 空间自动化的命令行工具；基于 OneBot + NapCat，支持 AI 群日报与私聊机器人。

### AI / Agent / 插件（9）

- [zhaowen-mcp](projects/zhaowen-mcp.md) — 个人自用的 MCP 服务集合（15 个）：中文平台数据（小红书 / B站 / 热榜）、智能体会话检索、代码审阅、SSH 文件管理、识图生图生视频、API 用量监测等，供 Claude Code 等 MCP 客户端调用
- [digital-humanities-narrative](projects/digital-humanities-narrative.md) — 数字人文叙事 AI 分析引擎：人物关系网络与叙事生成（CLI + Web）
- [Ember](projects/Ember.md) — 从聊天记录中用 AI 生成人生纪念碑的数字悼亡工具
- [pilgrim-intel](projects/pilgrim-intel.md) — 统一 AI 情报聚合系统：多信源抓取、AI 摘要与 MCP 可查询
- [zhaowen-agent](projects/zhaowen-agent.md) — 智能体控制经验笔记本：上下文工程、按需 MCP、热重载边界等方法沉淀（存方法不存实现），附练习小工具
- [zhaowen-dsh](projects/zhaowen-dsh.md) — DSH 工具集：多 Agent 团队编排插件 @zhuobichen/dsh-team + Claude Code 风格 TUI (dsh-cc-tui) + 终端客户端 (dsh-term)
- [zhaowen-mods](projects/zhaowen-mods.md) — 给 AI 客户端做的外挂合集（一个仓库两个市场）：Claude Code 3 个 mod（余额/月相/读书窗格）+ Codex 插件（deepseek-balance 移植版）
- [zhaowen-otherplugins](projects/zhaowen-otherplugins.md) — 其他 Zotero/工具类插件合集。目前包含 Collection Tags：在条目列表创建者右侧显示所属集合的彩色标签。
- [zhaowen-skill](projects/zhaowen-skill.md) — 可复用 Skill 集合（Claude Code / Agent Skill 格式）：文档转换、公众号操作、视频分析、科研工具等。

### 阅读 / 知识库（1）

- [zhaowen-github-wiki](projects/zhaowen-github-wiki.md) — 朝闻的 GitHub 项目索引导航：公开项目按分类 / 语言 / Star 可检索，每周自动刷新

### 工具 / CLI（3）

- [zhaowen-apps](projects/zhaowen-apps.md) — 自用的 App 与桌面软件合集。目前两个 Android App：MapMate（高德地图 + DeepSeek Agent，骑行导航）与 卷灵（拍试卷 → 本机解析 → 答案回传手机）。Java · Material3
- [zhaowen-cli](projects/zhaowen-cli.md) — 个人自用 CLI 小工具集：OneNote 读取 / Windows 便签 / 智能体对话管理，子目录独立可用，原仓库历史完整保留
- [zhuobichen](projects/zhuobichen.md) — 👋 My GitHub profile
