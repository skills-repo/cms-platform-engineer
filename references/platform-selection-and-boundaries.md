# 平台选型与边界判定

> CMS 方向最大的浪费是"用错平台"：把需要编辑自由度的营销页塞进 headless，
> 或把多通道内容体系做成 WordPress 页面。选型先于建模，建模先于写代码。

## 一、四类平台的本质差异

| 形态 | 代表 | 内容存储 | 强项 | 代价 | 适合 |
|------|------|---------|------|------|------|
| 传统单体 CMS | WordPress + Gutenberg | 与渲染耦合（文章/区块序列化） | 编辑体验成熟、插件生态最大、部署简单 | 多通道复用弱、升级迁移成本高 | 内容站、博客、营销页、中小电商 |
| Headless CMS | Sanity / Contentful / Payload | 纯内容 API，与呈现解耦 | 多通道、结构化强、版本与 API 友好 | 需自建前端、编辑 UI 要配置 | App+Web 同源、多语言、多端投放 |
| 可视化建站 | Webflow | 设计器内的集合 + 静态发布 | 设计即交付、非技术可维护 | 组件/逻辑受平台约束、迁移锁定 | 营销站、作品集、快速上线的品牌页 |
| 电商 CMS | Shopify / WooCommerce | 商品/订单为中心 | 交易链路完整 | 内容与商品模型不同构 | 商品运营（归 `ecommerce-master`） |

## 二、选型决策树

```
内容是否要同时喂给 ≥2 个通道（Web/App/小程序/第三方）？
├─ 是 → Headless CMS
│        └─ 需要设计者零代码编辑？→ 配 Sanity Studio / Contentful 编辑器界面
└─ 否 → 单通道 Web
         ├─ 编辑者是非技术人员、要快速上线？→ Webflow（可视化）
         ├─ 需要大量插件/SEO 内容运营/ wp-admin 熟悉度？→ WordPress
         └─ 内容其实以商品/订单为中心？→ 电商 CMS（→ ecommerce-master，非本库）

是否预期 1-2 年内换 CMS / 重构前端？
├─ 是 → 优先 headless（内容与呈现解耦，换前端不动内容）
└─ 否 → 单体也可，但建模仍按"内容即数据"原则（见 content-modeling-decisions）
```

## 三、边界红线（避免与既有仓库重叠）

- **商品/订单/支付/店铺运营** → `skills-repo/ecommerce-master`。本库只处理"内容"侧，即使底层是 WooCommerce / Shopify，只要任务是商品管理就不归本库。
- **通用前端组件/CSS/构建** → `skills-repo/ai-fullstack-engineer`、`skills-repo/design-studio`。本库只处理 CMS 平台特有的组件/模板层。
- **纯文档写作**（README/API 文档）→ `skills-repo/docs-writer`；**内容营销文案** → `skills-repo/marketing-master`。
- **知识库/RAG 摄取** → `skills-repo/llm-wiki-expert`。本库是"内容从哪来、怎么存"，不是"内容怎么被检索问答"。

## 四、锁定风险评估清单

- [ ] 导出能力：源平台能否完整导出内容 + 资产 + 关系（WXR / API / 数据库）？
- [ ] schema 是否 as-code：迁移脚本能否纳入版本控制并重放？
- [ ] 富文本可移植性：是否绑定平台专有格式（Gutenberg block HTML / Portable Text / Webflow HTML）？
- [ ] URL 结构稳定性：换平台后重定向映射是否可生成？
- [ ] 编辑体验成本：换平台后内容作者要重新学什么？

## 五、与组织其他技能的协作路径

1. 先在本库做选型（`platform-selection-and-boundaries.md`）与建模（`content-modeling-decisions.md`）。
2. 落到 WordPress → `wp-block-theme-dev`；落到 headless → `headless-cms-modeling`；落到 Webflow → `webflow-component-cms`。
3. 发生平台切换 → `cms-schema-migration` + `migration-and-cutover-playbook.md`。
4. 涉及 UI 可访问性 → 交叉 `skills-repo/accessibility-engineer`；涉及前端构建 → `skills-repo/ai-fullstack-engineer`。
