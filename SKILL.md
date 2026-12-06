---
name: cms-platform-engineer
description: >-
  CMS 内容平台工程技能库：WordPress 区块/主题开发、Headless CMS 结构化内容建模、
  Webflow 代码组件与 CMS 集合、跨 CMS schema 迁移与割接；用平台选型边界、内容建模决策树与
  迁移/交付五件套门禁，把"照着页面堆字段"升级为可复用、可迁移、可验证的内容工程。
  触发词："WordPress"、"Gutenberg"、"Headless CMS"、"Sanity"、"Contentful"、"Webflow"、"内容建模"、"CMS 迁移"。
agent_created: true
metadata:
  version: 1.0.0
  category: 内容平台工程
  difficulty: 进阶
  architecture: superpower
---

# CMS 内容平台工程师

> 把 AI 助手变成一名内容平台工程搭档：先选对平台、建对模型，再让每次迁移与交付都有映射、有对账、有验证证据。

本技能采用 **superpower 架构**：`SKILL.md` 只做路由，深层 playbook 放在 `references/` 中
**按需加载**，细粒度能力放在 `skills/` 子技能，确定性任务交给 `scripts/`，可复用模板放在 `assets/`。

覆盖 WordPress / Sanity / Contentful / Webflow 等内容平台的建模、开发、迁移与交付；不替代平台官方文档、
不代为执行生产割接、不处理商品订单运营（归 `ecommerce-master`）。与 `ai-fullstack-engineer`（前端实现）、
`accessibility-engineer`（无障碍）、`llm-wiki-expert`（知识检索）是协作关系。

## 何时使用

- 为内容站/多通道产品选择 CMS 形态，判断单体 vs headless vs 可视化建站
- 设计或评审结构化内容模型：引用 vs 嵌入、复用策略、分类法、多语言
- 开发 Gutenberg 区块与区块主题，处理动态渲染、deprecation 迁移、构建验证
- 构建/部署 Webflow 代码组件，设计或批量更新 CMS 集合字段
- 跨 CMS 迁移或 schema 变更：产出映射表、迁移脚本、对账与割接方案
- 用脚本做迁移映射字段门禁与交付五件套/三层验证证据门禁

## 能力索引（超级技能路由）

| 任务 | 读取 / 调用 | 关键词（grep 线索） |
|------|------------|---------------------|
| 四类平台差异、选型决策树、与既有仓库的边界红线 | [references/platform-selection-and-boundaries.md](references/platform-selection-and-boundaries.md) | 选型 单体 headless Webflow 电商边界 锁定风险 通道 |
| 复用光谱、引用 vs 嵌入、分类法、页面形状反模式 | [references/content-modeling-decisions.md](references/content-modeling-decisions.md) | 内容建模 reference embed taxonomy 分类法 多语言 评审清单 |
| 迁移五工件、抽取/转换/验证、割接与失败模式 | [references/migration-and-cutover-playbook.md](references/migration-and-cutover-playbook.md) | 迁移 inventory mapping Portable Text ID 映射 重定向 割接 回滚 |
| 交付五件套、三层验证、跨平台检查清单 | [references/cms-delivery-and-verification.md](references/cms-delivery-and-verification.md) | 交付清单 validate verify test 对账 证据 门禁 |
| WordPress 区块与主题开发 | [skills/wp-block-theme-dev/SKILL.md](skills/wp-block-theme-dev/SKILL.md) | WordPress Gutenberg block.json render.php deprecated wp-env 区块主题 |
| Headless CMS 内容建模 | [skills/headless-cms-modeling/SKILL.md](skills/headless-cms-modeling/SKILL.md) | 内容建模 Sanity Contentful schema 引用 嵌入 复用光谱 |
| CMS schema 迁移与内容搬迁 | [skills/cms-schema-migration/SKILL.md](skills/cms-schema-migration/SKILL.md) | 迁移 schema-as-code contentful-migration Portable Text 割接 对账 |
| Webflow 代码组件与 CMS 集合 | [skills/webflow-component-cms/SKILL.md](skills/webflow-component-cms/SKILL.md) | Webflow code component webflow.json DevLink CMS collection library share |
| 迁移映射字段门禁 | [scripts/migration_gate.py](scripts/migration_gate.py) | migration_gate mapping reconciliation cutover strict selfcheck 重定向 |
| 交付五件套与三层验证门禁 | [scripts/cms_readiness_gate.py](scripts/cms_readiness_gate.py) | cms_readiness_gate validate verify test ready strict selfcheck |
| 迁移清单模板 | [assets/migration-manifest.example.json](assets/migration-manifest.example.json) | source_platform target_platform mappings reconciliation cutover |
| 交付清单模板 | [assets/delivery-checklist.example.json](assets/delivery-checklist.example.json) | change_summary mapping rollback_plan known_unknowns verifications |

> 路由规则：判断、选型、边界问题读 `references/`；要动手做某类平台任务调 `skills/`；
> 可重复的确定性检查交给 `scripts/`；产物模板从 `assets/` 复制。
> 子技能回链必须用 `../../references/x.md`，不能写 `references/x.md`。

## 内置脚本（确定性、可重复执行）

- [scripts/migration_gate.py](scripts/migration_gate.py) — 校验迁移映射表与对账报告的字段完备性：
  必填字段、跳过理由、源 ID 重复、数量差额可解释、ready/done 态的验证证据/回滚/重定向；`--selfcheck` 自证。
- [scripts/cms_readiness_gate.py](scripts/cms_readiness_gate.py) — 校验交付五件套与三层验证证据，
  ready/delivered 态强制真实环境测试证据；`--selfcheck` 自证。

```bash
python3 scripts/migration_gate.py --help
python3 scripts/migration_gate.py --input assets/migration-manifest.example.json --strict --json
python3 scripts/migration_gate.py --selfcheck --json
python3 scripts/cms_readiness_gate.py --input assets/delivery-checklist.example.json --strict --json
python3 scripts/cms_readiness_gate.py --selfcheck --json
```

## 模板资源

- [assets/migration-manifest.example.json](assets/migration-manifest.example.json) — 迁移清单模板：映射 + 对账 + 割接。
- [assets/delivery-checklist.example.json](assets/delivery-checklist.example.json) — 交付清单模板：五件套 + 三层验证证据。

## 核心原则（始终遵循）

1. **选型先行**：单体 / headless / 可视化建站按通道数与编辑者定，不按熟悉度定。
2. **内容即数据**：按语义建模，不按页面布局堆字段；展示参数留给呈现层。
3. **迁移 as-code**：schema 变更与内容搬迁都写成可重放脚本，控制台手点不算交付。
4. **验证分层**：结构校验、回读、真实环境固定数据测试各成立，才允许割接发布。
5. **渐进式加载**：先读路由表与对应 `references/`，再动手；不凭记忆猜平台 CLI 与 API。
6. **明确边界**：脚本只做字段级门禁与候选发现，不给合规结论、不替用户执行生产割接。

## 与其他技能协作

- 商品/订单/店铺运营 → `skills-repo/ecommerce-master`
- 前端组件、CSS、构建链路 → `skills-repo/ai-fullstack-engineer`、`skills-repo/design-studio`
- 无障碍审计 → `skills-repo/accessibility-engineer`
- 知识库/RAG 检索 → `skills-repo/llm-wiki-expert`
- 文档与营销文案 → `skills-repo/docs-writer`、`skills-repo/marketing-master`
