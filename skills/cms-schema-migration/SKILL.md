---
name: cms-schema-migration
description: >-
  CMS schema 迁移与内容搬迁：迁移脚本 as-code、源站到目标的文档类型/字段/引用/Portable Text/资产映射、
  内容清单、重定向与割接验证；把"导出再导入碰运气"变成可重放、可校验、可回滚的内容工程。
  触发词："CMS 迁移"、"内容迁移"、"schema migration"、"contentful-migration"、"Portable Text"、"割接"。
source:
  type: derived
  repo: contentful/skills
  path: skills/contentful-migration/SKILL.md
  version: 1.0.0
  updated: 2026-12-04
  upstream: https://github.com/contentful/skills/blob/main/skills/contentful-migration/SKILL.md
  derives_from: "改编自 contentful 官方 skills 的 contentful-migration（skills.sh 4133/2237 installs，⭐44，2026-12-04 活跃）：保留 migration-as-code、内容类型/字段/编辑器界面变更与 entry transform 主线；并融合 sanity-io/agent-toolkit 的 sanity-migration（25974 installs）关于内容清单、重定向与割接的流程，本地化重写。"
metadata:
  author: skills-repo
  category: 内容平台工程
  difficulty: 专家
  version: 1.0.0
---

# CMS Schema 迁移与内容搬迁

> 迁移不是 lift-and-shift，而是一次内容策略 + ETL 工程：先盘清源站有什么，再定映射，
> 用脚本重放，最后用验证与重定向把流量和 SEO 一起搬过去。

## 何时使用

- 从一个 CMS 迁到另一个（WordPress/WXR、Contentful、Sanity、Strapi、Webflow、Drupal、Markdown/MDX 等）
- 在同平台内做 schema 变更：新增/改名/删除内容类型与字段、改校验规则、换编辑器布局
- 富文本格式互转（HTML / Portable Text / Markdown）与引用关系重建
- 大规模内容导入后的校验、重定向与割接

## 迁移流程（强制顺序）

```
1. 内容清单（inventory）
   源类型 / 数量 / 语言 / 草稿范围 / 资产 / 关系类型
2. 映射设计（mapping）
   文档类型、对象类型、引用、Portable Text 字段、资产字段、ID 策略、跳过内容
3. 迁移计划（先于代码产出）
   源访问方式、内容范围、schema 决策、抽取、转换、导入、验证、重定向、割接
4. 脚本实现
   确定性、可重放；不做一次性手工内容操作
5. 验证
   数量对账、字段完整、引用有效、富文本无损、资产可达、重定向命中
6. 割接
   冻结窗口、增量同步、DNS/发布切换、回滚预案
```

## 决策要点

- **schema 变更 as-code**：用平台迁移库（如 `contentful-migration`）写 TypeScript 脚本，把内容类型/字段/校验/编辑器界面变更纳入版本控制；禁止在控制台手点后无法复现。
- **ID 与引用**：先定 ID 映射表，再搬引用；否则关系全断。保留源 ID 到目标 ID 的可追溯映射。
- **富文本**：HTML → Portable Text 转换要显式处理标题层级、列表、链接、嵌入对象；转换后抽样人工比对。
- **草稿与状态**：明确是否迁草稿、状态如何映射；不把生产草稿误发为公开内容。
- **重定向**：URL 结构变化必须产出旧→新映射并验证 HTTP 状态，否则 SEO 归零。
- **验证门禁**：数量、字段、引用、资产、重定向五类检查全部通过才允许割接。

## 坑与边界

- 平台 API 有限流与批量上限；脚本要有分页、重试与断点续跑，不能"跑一半手工补"。
- 删除字段/类型前必须确认无引用残留；软删除优于硬删除。
- 编辑器界面配置（widget/layout）属于展示层，迁移中丢失不阻断内容，但要在交付说明中标注。
- 不替用户执行生产割接；只产出计划、脚本、验证报告与回滚建议。
- 平台 CLI / SDK 的具体命令以官方文档为准，本技能不编造参数。

## 与其他技能协作

- 目标端建模决策 → `headless-cms-modeling`
- WordPress 区块迁移兼容 → `wp-block-theme-dev`
- Webflow 内容集合 → `webflow-component-cms`
- 数据对账与脚本化校验 → `skills-repo/data-scientist`
