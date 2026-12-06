# CMS 内容平台工程师（cms-platform-engineer）

> WordPress / Headless CMS / Webflow 内容平台的建模、开发、迁移与交付技能库（superpower Level A）。

把 AI 助手变成内容平台工程搭档：先选对平台、建对内容模型，再让每次 schema 变更与内容迁移
都带映射表、对账报告与三层验证证据。四个子技能均改编自平台官方社区技能，全部 `derived`。

## 安装

```bash
# 整库安装（推荐）：拿到路由层 + 全部 references/scripts/assets
npx skills add skills-repo/cms-platform-engineer

# 单技能安装：只要某一个细粒度能力
npx skills add skills-repo/cms-platform-engineer@wp-block-theme-dev
npx skills add skills-repo/cms-platform-engineer@headless-cms-modeling
npx skills add skills-repo/cms-platform-engineer@cms-schema-migration
npx skills add skills-repo/cms-platform-engineer@webflow-component-cms
```

## 技能清单

| 子技能 | 覆盖 | 来源 |
|--------|------|------|
| `wp-block-theme-dev` | Gutenberg 区块 / 区块主题：block.json、动态渲染、deprecation、wp-env | derived ← wordpress/agent-skills（官方，5.8K installs） |
| `headless-cms-modeling` | 结构化内容建模：引用 vs 嵌入、复用光谱、分类法、多语言 | derived ← sanity-io/agent-toolkit（官方，5.4K/25.9K installs） |
| `cms-schema-migration` | 跨 CMS 迁移：迁移 as-code、ID 映射、Portable Text、割接与对账 | derived ← contentful/skills（官方，4.1K installs）+ sanity-migration |
| `webflow-component-cms` | Webflow 代码组件与 CMS 集合：CLI 构建部署、DevLink、组件审计 | derived ← webflow/webflow-skills（官方，1.1K installs） |

## 架构（superpower Level A）

```
SKILL.md          L1 路由层（唯一入口）
references/       L2 深层 playbook（4 篇，按需加载）
skills/           L3 细粒度子技能（4 个，可单独安装）
scripts/          L4 确定性门禁脚本（2 个，带 --selfcheck）
assets/           L5 可复用模板（2 个 JSON 清单）
```

四个 references 主题：平台选型与边界、内容建模深度决策、迁移与割接 playbook、交付与验证框架。

## 确定性脚本

```bash
python3 scripts/migration_gate.py --help
python3 scripts/migration_gate.py --input assets/migration-manifest.example.json --strict --json
python3 scripts/migration_gate.py --selfcheck --json
python3 scripts/cms_readiness_gate.py --input assets/delivery-checklist.example.json --strict --json
python3 scripts/cms_readiness_gate.py --selfcheck --json
```

脚本只做字段级门禁与候选发现，不连平台、不替用户执行生产割接，也不替代真实环境验证。

## 边界

- 商品/订单/支付/店铺运营 → `skills-repo/ecommerce-master`（即使底层是 WooCommerce / Shopify）
- 通用前端组件与构建 → `skills-repo/ai-fullstack-engineer`、`skills-repo/design-studio`
- 无障碍审计 → `skills-repo/accessibility-engineer`
- 知识库 / RAG 检索 → `skills-repo/llm-wiki-expert`

## 来源与授权

子技能全部改编自平台官方 agent skills，来源 URL 与上游路径见各子技能 `source` 字段；
上游路径已用 `gh api repos/<o>/<r>/git/trees/HEAD?recursive=1` 实测。采用 MIT 许可证。
