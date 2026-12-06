---
name: wp-block-theme-dev
description: >-
  WordPress 区块与区块主题开发：block.json 元数据、动态渲染 render.php/render_callback、
  属性与序列化、deprecated 迁移、viewScriptModule、@wordpress/scripts 构建与 wp-env/wp-playground 验证；
  把"能编辑的页面"变成结构稳定、可升级、可测试的 Gutenberg 区块与主题。
  触发词："WordPress"、"Gutenberg"、"block.json"、"区块主题"、"wp-env"、"render.php"。
source:
  type: derived
  repo: wordpress/agent-skills
  path: skills/wp-block-development/SKILL.md
  version: 1.0.0
  updated: 2026-12-03
  upstream: https://github.com/wordpress/agent-skills/blob/main/skills/wp-block-development/SKILL.md
  derives_from: "改编自 wordpress 官方 agent-skills 的 wp-block-development（skills.sh 5849/4564/4505 installs，⭐2433，2026-12-03 活跃）：保留 block.json 字段、动态渲染、deprecation、构建工具链主线；本地化重写并补确定性门禁与交付清单。"
metadata:
  author: skills-repo
  category: 内容平台工程
  difficulty: 进阶
  version: 1.0.0
---

# WordPress 区块与主题开发

> Gutenberg 区块不是"一段带样式的 HTML"——它是一份带版本的序列化契约：`block.json` 定义存储形状，
> `deprecated` 负责历史内容迁移，构建与 wp-env 验证负责让契约跨 WordPress 版本稳定。

## 何时使用

- 新建 Gutenberg 区块，或改动已有区块的 `block.json`（attributes/supports/render/viewScriptModule）
- 区块"编辑器里正常、前台不显示"或"属性保存后丢失"的故障定位
- 为区块增加动态渲染（`render.php` / `render_callback`）并需要服务端数据
- 区块结构演进后要做 `deprecated` 版本迁移，不能让旧文章块失效
- 用 `@wordpress/scripts` / `create-block` / `wp-env` / `wp-playground` 搭建可复现开发与验证环境

## 核心决策

1. **先定位再动手**：仓库是插件、主题还是整站（`wp-content/` 存在）？区块根目录是哪个含 `block.json` 的目录？
   整站场景下必须明确区块属于哪个插件/主题，避免改错副本。
2. **优先脚手架**：新区块用 `@wordpress/create-block` 生成骨架，不要手写目录结构；既有区块在根目录 `block.json` 上做最小改动。
3. **静态 vs 动态**：内容完全存于 post content → 静态保存；需要服务端实时数据（最新文章、用户态、数据库）→ `render.php` / `render_callback`，
   并把动态部分从序列化属性中剥离。
4. **演进必带迁移**：任何 attributes/标记结构变化都要新增 `deprecated` 版本与 `migrate`，旧文章不改库也能升级渲染。
5. **模块后缀要匹配版本**：`viewScriptModule` 依赖 WordPress 7.0+ 的脚本模块体系，目标版本低于此则用 `viewScript`。
6. **验证而非目测**：`wp-env start` / `wp-playground` 起真实 WP 环境，跑 `@wordpress/scripts` 的 lint/test，再人工在编辑器插入区块回读。

## 工作流

```
定位（插件/主题/整站 + 区块根目录）
  → 选择路径（新建 scaffold / 既有最小改动）
  → 判定渲染形态（静态保存 vs render.php 动态）
  → 编写 block.json + edit/save + 样式
  → 若改结构：补 deprecated + migrate
  → 构建（@wordpress/scripts build）
  → wp-env / wp-playground 验证（编辑器插入 → 保存 → 前台回读 → 刷新后属性仍在）
  → 交付（变更说明 + 兼容 WP 版本区间 + 迁移影响面）
```

## 坑与边界

- 修改 `attributes.source` 或选择器会让既有内容"块失效"，必须先写 `deprecated` 再改，不能只改当前版本。
- `render.php` 中的数据库查询要准备语句与权限校验，不能把服务端数据直接拼进输出。
- `wp-env` 不是生产环境；性能与缓存结论不得从 wp-env 外推。
- 不替用户决定上线与回滚时机；只提供变更面、迁移影响与验证证据。

## 与其他技能协作

- 内容模型设计（自定义字段 / headless 切分）→ `headless-cms-modeling`
- CMS 迁移与 schema 变更 → `cms-schema-migration`
- 前端组件与可访问性 → `skills-repo/design-studio`、`skills-repo/accessibility-engineer`
- 电商店铺侧（WooCommerce 商品运营）→ `skills-repo/ecommerce-master`（本技能不覆盖商品/订单运营）
