# Synthetic MCP contract example — equipment reservation

This is an invented, isolated equipment-booking example for exercising the ShoStack method. Nothing here is copied from a private service, deployed, or expected to be callable. The docs origin uses the reserved example.invalid domain intentionally. Replace every domain convention with the adopting project's actual executable contract.

Files:
- [tool-definition.json](tool-definition.json): a complete synthetic tool definition with input and success-output schema.
- [schema-cases.json](schema-cases.json): positive/negative static fixtures, including whitespace in an operation key and incorrect omitted/null/type assumptions.
- [check-fixtures.py](check-fixtures.py): offline JSON Schema 2020-12 checker for these illustrative fixtures (requires Python and the jsonschema package).

## 1. Discover the right operation and target

In a fictional authorized catalogue, list_equipment_slots is a read, create_reservation creates state, and get_reservation verifies it. These are **application example names**, not MCP standard methods. An actual implementation must expose the real definitions and approved discovery paths. The example deliberately uses a narrow write rather than a generic booking action. The tool definition states where dynamic slot IDs and versions come from, how to construct the request identity, how to verify a committed receipt and where to find further docs.

An equipment reservation's purpose can contain ordinary prose. Its operation key cannot. The exact key format here is fictional and is not prescribed by MCP or ShoStack. A project must choose and enforce its own format, uniqueness scope and retention. In an actual client generate request identities with a suitable collision-resistant mechanism rather than reuse example constants.

## 2. Expected authorized journey

1. Discover the actual tool definitions from the connected service using a supported MCP client. Discover a permitted slot and its exact version through the read operation.
2. Resolve any required approval and current availability. Construct a valid new request identity according to the actual write contract.
3. Invoke create_reservation once. Inspect both the tool error status and the structured/text result. Preserve the returned receipt identity.
4. Use get_reservation with the exact returned identifier and current actor to verify the committed reservation.

A valid schema is necessary but not sufficient: availability, current grants, current revision and concurrency are dynamic domain checks.

## 3. Example rejection and recovery

If a client puts the prose reason into request_key, the static validator must reject that field. An illustrative application diagnostic is:

    VALIDATION_ERROR | create_reservation | request_key | pattern
    Use op_ followed by 16 lowercase ASCII letters or digits.
    This is an operation identity, not a natural-language purpose.
    Outcome: not_committed. Recovery: correct_input.
    Correlation: example-correlation-01.
    Documentation: https://example.invalid/docs/api/create-reservation

Use the supported version's MCP tool error result (isError true with actionable text); optionally carry the equivalent structured diagnostics through a compatible documented envelope. Do not return a success receipt or imply the user lacks permission merely because a static key is invalid. The correction is safe only if the original rejection is definitively non-committing. On ambiguous transport failure, reconcile or replay the original valid key and identical payload instead.

## 4. Static schema verification

Use a standards-compliant validator that supports the declared JSON Schema dialect. Validate the tool's input and output schemas themselves first. For every valid fixture assert acceptance; for every invalid fixture assert rejection and the relevant rule/field, allowing additional applicable errors. No fixture asserts a live resource exists. All strings are synthetic.

The example uses both explicit min/max length and a pattern so the constraints are visible and independently testable. It also distinguishes omission of optional purpose (valid) from explicit null (invalid). Test exact JSON types without coercion; the adopting project's executable model and generated projection must agree. For tools with real custom format constraints, enable format checks or explicit model validation as appropriate.

From the repository root, in a suitable isolated Python environment with the optional dependency installed:

```sh
python -m pip install jsonschema==4.26.0
python starter/mcp/check-fixtures.py
```

The checker validates both schemas, tests every positive/negative fixture and checks the declared error rule/field. The dependency is explicit; the checker itself performs no network calls or mutations. On 9 December 2026 all 19 fixtures passed with jsonschema 4.26.0. This verifies the synthetic static examples only; it does not validate a deployed MCP tool or the full protocol envelope.

## 5. Runtime scenarios the fixtures do not prove

| Scenario | Required evidence in an adopting project |
|---|---|
| Known rejection then corrected key | Zero records after invalid attempt; exactly one intended reservation after corrected authorized write. |
| Duplicate same identity/payload | Original receipt returned; no extra reservation. |
| Same identity, changed payload | Explicit conflict; no new effect. |
| Lost response after successful commit | Reconciliation returns original receipt or authoritative outcome. |
| Stale slot revision | Clear conflict without booking another slot. |
| Two clients compete for one slot | Domain uniqueness/invariant holds; each result accurately describes outcome. |
| Different actor, unauthorized target | No effect or protected information disclosure. |
| Revocation after cached discovery | Write rejected at execution despite cached definition. |
| Host strips metadata | Text error identifies field, allowed rule, outcome and reference. |
| Official docs and generated schema | Real operation link resolves to actual installed definition and working examples. |
| Fresh agent without code access | Discovers correct read and write, handles invalid input, verifies receipt with no cheat sheet. |

These examples are reference material and static fixtures, not a runnable MCP server, authorization policy or measured operational benchmark. Use the [adoption/audit template](../templates/mcp-adoption-audit.md) and [engineering standard](../../docs/MCP-ENGINEERING-STANDARD.md) for real integration evidence.
