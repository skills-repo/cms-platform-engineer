#!/usr/bin/env python3
"""migration_gate.py — CMS 迁移映射表与对账报告的字段级门禁。

判定"映射与对账材料是否自洽完备"，不连平台、不验证真实远端状态，
不替代人工对内容/资产/重定向的实环境核验。
支持 --help / --json / --strict / --selfcheck。
"""

import argparse
import json
import sys

REQUIRED_TOP = ["source_platform", "target_platform", "mappings", "reconciliation", "cutover"]
ALLOWED_CUTOVER = {"planned", "validated", "ready", "done"}
REQUIRED_MAP = ["source_type", "target_type", "fields", "id_strategy"]
REQUIRED_RECON = ["type", "source_count", "target_count", "skipped", "reference_check"]


def validate(data):
    errors = []
    if not isinstance(data, dict):
        return [{"code": "not_object", "message": "根节点必须是对象"}]
    for key in REQUIRED_TOP:
        if key not in data or data[key] in (None, "", [], {}):
            errors.append({"code": "missing_field", "field": key,
                           "message": f"必填字段 {key} 缺失或为空"})

    # 映射表逐条校验
    maps = data.get("mappings")
    if isinstance(maps, list):
        seen_ids = set()
        for i, m in enumerate(maps):
            if not isinstance(m, dict):
                errors.append({"code": "bad_mapping", "field": f"mappings[{i}]",
                               "message": "映射条目必须是对象"})
                continue
            for key in REQUIRED_MAP:
                if key not in m or m[key] in (None, "", [], {}):
                    errors.append({"code": "missing_mapping_field",
                                   "field": f"mappings[{i}].{key}",
                                   "message": f"映射条目缺 {key}"})
            if not isinstance(m.get("fields"), dict) or not m["fields"]:
                errors.append({"code": "empty_field_map", "field": f"mappings[{i}].fields",
                               "message": "字段映射不能为空"})
            if isinstance(m.get("skipped_fields"), list):
                for s in m["skipped_fields"]:
                    if not (isinstance(s, dict) and s.get("field") and s.get("reason")):
                        errors.append({"code": "skip_without_reason",
                                       "field": f"mappings[{i}].skipped_fields",
                                       "message": "跳过字段必须写明 field 与 reason"})
            if m.get("source_id") is not None:
                sid = str(m["source_id"])
                if sid in seen_ids:
                    errors.append({"code": "duplicate_source_id",
                                   "field": f"mappings[{i}].source_id",
                                   "message": "源 ID 重复会导致引用错配"})
                seen_ids.add(sid)

    # 对账逐条校验
    recon = data.get("reconciliation")
    if isinstance(recon, list):
        for i, r in enumerate(recon):
            if not isinstance(r, dict):
                errors.append({"code": "bad_reconciliation", "field": f"reconciliation[{i}]",
                               "message": "对账条目必须是对象"})
                continue
            for key in REQUIRED_RECON:
                if key not in r or r[key] in (None, ""):
                    errors.append({"code": "missing_recon_field",
                                   "field": f"reconciliation[{i}].{key}",
                                   "message": f"对账条目缺 {key}"})
            sc, tc = r.get("source_count"), r.get("target_count")
            if isinstance(sc, int) and isinstance(tc, int) and sc != tc:
                skipped = r.get("skipped")
                if not (isinstance(skipped, int) and skipped > 0 and sc - skipped == tc):
                    errors.append({"code": "count_mismatch",
                                   "field": f"reconciliation[{i}]",
                                   "message": "源/目标数量不一致且跳过数无法解释差额"})

    # 割接状态与验证证据
    cutover = data.get("cutover")
    if isinstance(cutover, dict):
        status = cutover.get("status")
        if status is not None and status not in ALLOWED_CUTOVER:
            errors.append({"code": "bad_cutover_status", "field": "cutover.status",
                           "message": f"status 必须是 {sorted(ALLOWED_CUTOVER)} 之一"})
        if status in ("ready", "done"):
            if not cutover.get("validation_evidence"):
                errors.append({"code": "no_validation_evidence", "field": "cutover.validation_evidence",
                               "message": "ready/done 态必须给出五类验证证据"})
            if not cutover.get("rollback_plan"):
                errors.append({"code": "no_rollback_plan", "field": "cutover.rollback_plan",
                               "message": "ready/done 态必须有回滚预案"})
            if not cutover.get("redirect_map"):
                errors.append({"code": "no_redirect_map", "field": "cutover.redirect_map",
                               "message": "ready/done 态必须有重定向映射"})
    return errors


SELFCHECK_BAD = {
    "source_platform": "wordpress", "target_platform": "sanity",
    "mappings": [
        {"source_type": "post", "target_type": "article", "fields": {"title": "title"},
         "id_strategy": "preserve", "source_id": "1",
         "skipped_fields": [{"field": "html"}]},
        {"source_type": "page", "target_type": "page", "fields": {"body": "body"},
         "id_strategy": "preserve", "source_id": "1"},
    ],
    "reconciliation": [{"type": "post", "source_count": 10, "target_count": 7,
                        "skipped": 0, "reference_check": "ok"}],
    "cutover": {"status": "done"},
}


def selfcheck(as_json):
    good = {
        "source_platform": "wordpress", "target_platform": "sanity",
        "mappings": [{"source_type": "post", "target_type": "article",
                      "fields": {"title": "title", "body": "body"}, "id_strategy": "preserve",
                      "source_id": "1",
                      "skipped_fields": [{"field": "html", "reason": "由 Portable Text 转换承接"}]}],
        "reconciliation": [{"type": "post", "source_count": 10, "target_count": 9,
                            "skipped": 1, "reference_check": "ok"}],
        "cutover": {"status": "ready", "validation_evidence": "五类对账报告 2026-12-06",
                    "rollback_plan": "保留源站只读备份 30 天",
                    "redirect_map": ["/old → /new"]},
    }
    good_errors = validate(good)
    bad_codes = {e["code"] for e in validate(SELFCHECK_BAD)}
    expected = {"skip_without_reason", "duplicate_source_id",
                "count_mismatch", "no_validation_evidence", "no_rollback_plan", "no_redirect_map"}
    ok = not good_errors and expected.issubset(bad_codes)
    payload = {"selfcheck": "PASS" if ok else "FAIL",
               "good_errors": len(good_errors), "bad_codes": sorted(bad_codes)}
    print(json.dumps(payload, ensure_ascii=False) if as_json
          else f"selfcheck {payload['selfcheck']}: good_errors={payload['good_errors']} bad_codes={payload['bad_codes']}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="校验 CMS 迁移映射表与对账报告的字段完备性")
    ap.add_argument("--input", help="迁移清单 JSON 路径")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    ap.add_argument("--strict", action="store_true", help="有错误则退出 1")
    ap.add_argument("--selfcheck", action="store_true", help="用内置好/坏样本自证")
    args = ap.parse_args()
    if args.selfcheck:
        return selfcheck(args.json)
    if not args.input:
        ap.error("需要 --input 或 --selfcheck")
    try:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False) if args.json else f"读取失败: {e}")
        return 2
    errors = validate(data)
    if args.json:
        print(json.dumps({"input": args.input, "errors": errors,
                          "status": "PASS" if not errors else "FAIL"}, ensure_ascii=False))
    else:
        print(f"{args.input}: {'PASS' if not errors else 'FAIL'} ({len(errors)} errors)")
        for e in errors:
            print("  -", e["code"], e.get("field", ""), e["message"])
    return 1 if errors and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
