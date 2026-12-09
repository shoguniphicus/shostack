"""Validate the synthetic fixtures only; no server, network or domain effects."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
tool = json.loads((ROOT / "tool-definition.json").read_text(encoding="utf-8"))
cases = json.loads((ROOT / "schema-cases.json").read_text(encoding="utf-8"))


def matches_field(error, field):
    if field is None:
        return True
    if list(error.absolute_path) == [field]:
        return True
    if error.validator == "required":
        return field in error.validator_value and field not in error.instance
    if error.validator == "additionalProperties":
        return field in error.instance and field not in error.schema.get("properties", {})
    return False


count = 0
seen = set()
for direction, schema_name in [("input", "inputSchema"), ("output", "outputSchema")]:
    schema = tool[schema_name]
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    for expected_valid in [True, False]:
        group = ("valid_" if expected_valid else "invalid_") + direction + "s"
        for case in cases[group]:
            case_id = case["id"]
            if case_id in seen:
                raise AssertionError(f"Duplicate fixture identity: {case_id}")
            seen.add(case_id)
            errors = list(validator.iter_errors(case[direction]))
            if expected_valid:
                if errors:
                    raise AssertionError(f"{case_id}: expected acceptance")
            elif not any(e.validator == case["expected_invalid_rule"] and
                         matches_field(e, case.get("expected_field")) for e in errors):
                raise AssertionError(f"{case_id}: expected rejection at declared rule/field")
            print(f"PASS {case_id}")
            count += 1
print(f"{count} static fixtures passed; no MCP runtime or business behavior tested.")
