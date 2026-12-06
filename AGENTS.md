# AGENTS.md — cms-platform-engineer 使用指引

## 加载顺序（渐进式）

1. 先读根目录 `SKILL.md`：只看路由表，判断任务属于哪一类。
2. 选型 / 建模 / 迁移策略类问题 → 按需读 `references/` 对应 playbook，不要一次全读。
3. 明确要动手的平台任务 → 读对应 `skills/<name>/SKILL.md`。
4. 确定性检查 → 调 `scripts/` 脚本，先看 `--help`；模板从 `assets/` 复制。

## 目录约定（superpower）

- `SKILL.md` — L1 路由，不含长篇方法论；新增子技能必须在路由表加一行（含 grep 关键词）。
- `references/` — L2 深层 playbook，写子技能装不下的决策树、对照表、坑与检查清单。
- `skills/` — L3 细粒度可安装单元，每个含 `SKILL.md` 与 `source` 字段（Q5 必填）。
- `scripts/` — L4 确定性脚本，必须带 `--help`，建议带 `--selfcheck`。
- `assets/` — L5 可复用模板。

## 写作规则

- 子技能 `name` 必须与目录名一致；`source.type/repo/path` 必填。
- 子技能引用 playbook 用 `../../references/x.md`，不能用 `references/x.md`（会解析到不存在的路径）。
- 正文用中文，技术术语（block.json、Portable Text、DevLink 等）保留英文。
- 不删除或重命名已发布的 `skills/<name>/` 目录（破坏下游 `skills-lock.json`）。

## 边界

- 商品、订单、支付、店铺运营属于 `skills-repo/ecommerce-master`，本库不处理。
- 脚本只输出字段级门禁结果，不给合规结论、不执行生产割接、不连平台远端。
- 不在公开仓库写入凭据、客户内容或真实导出数据；导出物视为敏感材料。

## 提交前门禁

```bash
S=/Users/hope/skills-repo/skills-repo-admin/skills/transform-superpower/scripts
python3 $S/audit_architecture.py --repo cms-platform-engineer --strict
python3 $S/audit_readme_gates.py --repo cms-platform-engineer --strict
python3 $S/audit_link_integrity.py --repo cms-platform-engineer --strict
python3 $S/audit_registry.py --strict
```
