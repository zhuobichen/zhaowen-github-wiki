---
name: zhaowen-skill
visibility: public
language: Python
stars: 0
forks: 0
last_push: 2026-12-04
category: AI / Agent / 插件
archived: false
updated: 2026-12-04
---

# zhaowen-skill

> 可复用 Skill 集合（Claude Code / Agent Skill 格式）：文档转换、公众号操作、视频分析、科研工具等。

| 项 | 值 |
| --- | --- |
| 可见性 | 公开 |
| 语言 | Python |
| ⭐ Star | 0 |
| 🍴 Fork | 0 |
| 最近推送 | 2026-12-04 |
| 话题 | — |
| License | MIT |
| 主页 | — |
| 仓库 | https://github.com/zhuobichen/zhaowen-skill |

## 最近一次提交

`cf2f3cc` 2026-12-04 — feat(mathmodeling-audit): 新增数学建模交付审计 skill 交稿前回答一个问题：**论文里的每个数，凭什么是对的。** 不是"再读一遍"，是逐项对着独立权威来源核对。读完一遍

## README 摘录

zhaowen-skill

可复用 Skill 集合（Claude Code / Agent Skill 格式）。

目录分两类：**自制**（下面前两节）与**别人做的、上游迁入**（「上游迁入的第三方 Skill」一节）。
第三方目录的版权归上游作者，每个目录内都带上游 `LICENSE`；只给链接不存内容的见
[`INDEXED_SKILLS.md`](INDEXED_SKILLS.md)。

自制 Skill

`clz` 标记的是本人在另一台机器上的产出；`ylx` 标记的见下一节（他人产出、已标明归属）。

| Skill | 目录 | 用途 |
| 英雄联盟「海克斯大乱斗」（海斗/ARAM） | [`aram-mayhem-assistant/`](aram-mayhem-assistant/) | 数对局、复盘单局、查符文与英雄、看趋势/画像/出装/对位/队友、跨账号对比、导出报告 |
| docx 整页替换 | [`docx-page-replace/`](docx-page-replace/) | 在 .docx 里按**文本锚点**删掉一段正文（段落或表格行），原位插入「一图一页」的图片：把空白考核表页换成签字盖章扫描件、把整节换成扫描附件、往报告末尾插几页图。纯标准库实现（不需要 python-docx），带 `list` / `replace` / `check` 三个子命令；拒绝歧义锚点、拒绝覆盖原文件，`check` 校验 zip/XML/关系引用/图片是否超出版心。三个真踩过的坑写在 SKILL.md 里（DrawingML 命名空间、删表要补…

## 备注（人工）

<!-- manual:begin -->

<!-- manual:end -->
