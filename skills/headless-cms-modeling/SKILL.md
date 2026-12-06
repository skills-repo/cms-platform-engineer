---
name: headless-cms-modeling
description: >-
  Headless CMS 结构化内容建模：内容即数据而非页面、引用与嵌入的选择、复用光谱、关注点分离、
  分类法（扁平/层级/分面）、多通道内容架构，覆盖 Sanity/Contentful 等 schema 设计评审；
  把"照着设计稿建字段"变成可复用、可演进、面向未来通道的内容模型。
  触发词："内容建模"、"content modeling"、"schema 设计"、"Sanity"、"Contentful"、"reference vs embed"。
source:
  type: derived
  repo: sanity-io/agent-toolkit
  path: skills/content-modeling-best-practices/SKILL.md
  version: 1.0.0
  updated: 2026-12-04
  upstream: https://github.com/sanity-io/agent-toolkit/blob/main/skills/content-modeling-best-practices/SKILL.md
  derives_from: "改编自 sanity-io 官方 agent-toolkit 的 content-modeling-best-practices（skills.sh 5386/4241/25974 installs，⭐203，2026-12-04 活跃）：保留四条核心原则与引用/嵌入、复用光谱、分类法分解；本地化重写并补决策树与评审清单。"
metadata:
  author: skills-repo
  category: 内容平台工程
  difficulty: 进阶
  version: 1.0.0
---

# Headless CMS 内容建模

> 好的内容模型描述"这件事是什么"，而不是"这个页面长什么样"——后者会随改版作废，前者能喂给尚未存在的通道。

## 何时使用

- 新建项目，从零设计文档类型与字段形状
- 评审"这个内容该结构化还是自由文本""该做引用还是内嵌对象"
- 多通道投放（Web/App/打印/第三方 API）前规划内容复用
- 重构既有 schema：字段过于"页面形状"、内容重复、改一处要改多处
- 讨论分类法：标签、层级目录、分面筛选如何落地

## 核心原则（来自上游，本地化表述）

1. **内容是数据，不是页面**：按语义建模，不按展示布局建模。
2. **单一事实来源**：同一事实只存一份，其余通过引用关联；禁止复制粘贴式冗余。
3. **面向未来**：为尚未出现的通道预留结构，不为当前页面栓死字段。
4. **编辑者中心**：模型要让人能高效、无歧义地录入；字段命名对内容作者可读。

## 决策树

```
这段内容会被独立复用 / 在多处出现？
├─ 是 → 独立文档类型 + 引用（reference）
│        ├─ 需要随父级一起发布/删除、无独立生命周期？→ 内嵌对象（object）
│        └─ 有独立生命周期 / 需被多处引用？→ 引用
└─ 否 → 内嵌字段
         └─ 纯展示参数（颜色/顺序/隐藏）？→ 放到呈现层，不进内容模型

字段形状是否已包含展示语义（如 "homepageHeroBig"）？
├─ 是 → 拆成语义字段 + 呈现配置，重命名
└─ 否 → 保留

分类需求：
├─ 简单打标 → 扁平 taxonomy
├─ 有父子层级（地区/品类树）→ 层级 taxonomy
└─ 多维度交叉筛选 → 分面（多组扁平 tag 组合）
```

## 评审清单

- [ ] 每个文档类型能用一句话说明"它是什么"，不含页面/位置词
- [ ] 没有同一事实的两份存储；引用关系明确
- [ ] 引用 vs 内嵌的选择有理由（独立生命周期 / 复用范围）
- [ ] 没有把展示参数混进内容字段
- [ ] 分类法维度与筛选需求对应，非拍脑袋的标签堆
- [ ] 字段命名对内容作者可读，无内部缩写黑话
- [ ] 多通道场景下，新增通道不需要改 schema

## 坑与边界

- "复用光谱"两端是纯内嵌与完全独立文档，中间态需权衡编辑体验与查询复杂度，没有一刀切答案。
- 过度抽象（把一切做成引用）会让编辑体验碎片化、查询变复杂；以真实复用需求为准。
- 具体平台的 API/SDK 写法（Portable Text 序列化、GROQ 查询）交给对应平台文档与本库 `cms-schema-migration`，
  本技能只管建模决策层。
- 只出模型建议与评审结论，不替用户拍板业务分类体系。

## 与其他技能协作

- WordPress 区块的字段落地 → `wp-block-theme-dev`
- schema 变更与迁移脚本 → `cms-schema-migration`
- Webflow 集合字段 → `webflow-component-cms`
