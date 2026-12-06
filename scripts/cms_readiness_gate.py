#!/usr/bin/env python3
"""cms_readiness_gate.py — CMS 交付五件套与三层验证证据门禁。

判定"交付材料是否齐全可复核"，不连平台、不给合规结论、不替代真实环境验证。
支持 --help / --json / --strict / --selfcheck。
"""

import argparse
import json
import sys

ARTIFACTS = ["change_summary", "mapping", "validation_evidence", "rollback_plan", "known_unknowns"]
VERIFICATIONS = ["validate", "verify", "test"]
ALLOWED_STATUS = {"draft", "in_progress", "ready", "delivered"}


def validate(data):
    errors = []
    if not isinstance(data, dict):
        return [{"code": "not_object", "message": "根节点必须是对象"}]
    for key in ARTIFACTS:
        if key not in data or data[key] in (None, "", [], {}):
            errors.append({"code": "missing_artifact", "field": key,
                           "message": f"交付五件套缺 {key}"})
    ver = data.get("verifications")
    if isinstance(ver, dict):
        for v in VERIFICATIONS:
            if not ver.get(v):
                errors.append({"code": "missing_verification", "field": f"verifications.{v}",
                               "message": f"三层验证缺 {v} 证据"})
    else:
        errors.append({"code": "missing_verifications", "field": "verifications",
                       "message": "verifications 必须是对象并含 validate/verify/test"})
    status = data.get("status")
    if status is not None and status not in ALLOWED_STATUS:
        errors.append({"code": "bad_status", "field": "status",
                       "message": f"status 必须是 {sorted(ALLOWED_STATUS)} 之一"})
    if status in ("ready", "delivered"):
        for v in VERIFICATIONS:
            if not (isinstance(ver, dict) and ver.get(v)):
                errors.append({"code": "no_evidence_for_ready", "field": "verifications",
                               "message": "ready/delivered 态必须有三层验证证据"})
        if isinstance(ver, dict) and isinstance(ver.get("test"), str) and "real" not in ver["test"].lower() \
                and "真实" not in ver["test"] and "env" not in ver["test"].lower():
            errors.append({"code": "weak_test_evidence", "field": "verifications.test",
                           "message": "测试证据应指向真实环境，不接受纯口头结论"})
    return errors


SELFCHECK_BAD = {
    "change_summary": "x", "mapping": [], "validation_evidence": "ok",
    "rollback_plan": "", "known_unknowns": [],
    "verifications": {"validate": "schema ok", "verify": "", "test": "我检查过了"},
    "status": "delivered",
}


def selfcheck(as_json):
    good = {
        "change_summary": "新增 article 类型与 hero 字段",
        "mapping": [{"source": "post.title", "target": "article.title"}],
        "validation_evidence": "数量/字段/引用/资产/重定向五类对账通过",
        "rollback_plan": "保留源站只读备份与旧 DNS 30 天",
        "known_unknowns": ["旧版短代码未迁移"],
        "verifications": {"validate": "schema lint PASS",
                          "verify": "API 回读 12/12 条一致",
                          "test": "真实 wp-env 环境插入 + 前台回读 PASS"},
        "status": "ready",
    }
    good_errors = validate(good)
    bad_codes = {e["code"] for e in validate(SELFCHECK_BAD)}
    expected = {"missing_artifact", "missing_verification", "no_evidence_for_ready",
                "weak_test_evidence"}
    ok = not good_errors and expected.issubset(bad_codes)
    payload = {"selfcheck": "PASS" if ok else "FAIL",
               "good_errors": len(good_errors), "bad_codes": sorted(bad_codes)}
    print(json.dumps(payload, ensure_ascii=False) if as_json
          else f"selfcheck {payload['selfcheck']}: good_errors={payload['good_errors']} bad_codes={payload['bad_codes']}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="校验 CMS 交付清单与三层验证证据")
    ap.add_argument("--input", help="交付清单 JSON 路径")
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
