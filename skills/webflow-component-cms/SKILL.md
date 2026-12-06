---
name: webflow-component-cms
description: >-
  Webflow 代码组件与 CMS 集合工程：webflow CLI 的 React 代码组件创建/构建/校验/部署、
  webflow.json 配置、CMS 集合字段与批量更新、Designer 扩展与 DevLink、可访问性与资源审计；
  把"设计器里的手工搭建"变成可版本控制、可复用、可验证的组件交付。
  触发词："Webflow"、"code component"、"webflow CLI"、"DevLink"、"CMS collection"、"Designer extension"。
source:
  type: derived
  repo: webflow/webflow-skills
  path: plugins/webflow-skills/skills/code-component-command/SKILL.md
  version: 1.0.0
  updated: 2026-12-05
  upstream: https://github.com/webflow/webflow-skills/blob/main/plugins/webflow-skills/skills/code-component-command/SKILL.md
  derives_from: "改编自 webflow 官方 webflow-skills 的 code-component-command / component-audit / cms-collection-setup（skills.sh 1121/1113/1105 installs，⭐138，2026-12-05 活跃）：保留 CLI 环境核验、包管理器探测、构建部署与验证主线；本地化重写并补组件审计与 CMS 字段边界。"
metadata:
  author: skills-repo
  category: 内容平台工程
  difficulty: 进阶
  version: 1.0.0
---

# Webflow 代码组件与 CMS 集合

> Webflow 组件不是"贴一段 React"——它要走 CLI 的环境核验、配置、构建、校验、部署五步，
> 每一步都有可回读的证据；CMS 集合字段则是内容模型，不能当展示样式乱加。

## 何时使用

- 为 Webflow Designer 创建/更新可复用 React 代码组件
- 配置 `webflow.json`、构建打包并部署到工作区 library share
- 排查组件构建失败、部署后 Designer 不可见、属性不生效
- 设计或批量更新 Webflow CMS 集合字段
- 使用 DevLink / Designer 扩展，或做组件可访问性、资源审计

## 工作流（代码组件）

```
0. 环境核验
   webflow --version 确认 CLI 安装
   探测包管理器：package-lock.json(npm) / pnpm-lock.yaml(pnpm) / yarn.lock(yarn)
   无 lock 文件 → 询问用户，不擅自选
1. 项目状态
   已有 React 项目 → 读取现有配置；否则引导初始化
2. 配置
   写 webflow.json（组件入口、资源路径、库标识）
3. 构建
   用探测到的包管理器 install/build；禁止混用包管理器
4. 校验
   构建产物存在、组件元数据正确、无未解析资源引用
5. 部署
   webflow library share → 工作区认证（首次自动发生）→ 回读确认组件在 Designer 可见
```

## CMS 集合边界

- 集合字段是内容模型：命名按语义，不按页面位置；复用/引用决策走 `headless-cms-modeling`。
- 批量更新前先导出当前字段与条目快照，变更后做数量与字段对账。
- 集合 schema 变更若涉及跨系统迁移，走 `cms-schema-migration`，不在本技能里做破坏性改动。
- 资源（图片/字体）审计要检查可达性与体积，避免把设计稿大图直接灌入 CMS。

## 坑与边界

- Webflow CLI 操作必须用命令行执行并给出命令描述；不要用 MCP 工具替代 CLI 流程。
- 生成文件只读不改（改源码在源项目里改，重新构建）。
- DevLink 同步会覆盖本地代码，执行前确认分支与差异。
- 不替用户发布站点或改线上集合数据；只做到组件部署与变更说明。

## 与其他技能协作

- 内容模型原则 → `headless-cms-modeling`
- 跨 CMS 迁移 → `cms-schema-migration`
- 可访问性审计细则 → `skills-repo/accessibility-engineer`
- 前端构建与组件模式 → `skills-repo/ai-fullstack-engineer`
