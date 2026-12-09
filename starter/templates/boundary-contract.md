# Boundary contract — [capability]

## Authority
- Contract owner / single source of truth:
- Version and compatible clients:
- Canonical vs derived state:
- Caller identity/permissions:

## Interface
- Stable identifiers:
- Inputs, validation and outputs:
- State transitions if applicable:
- Error/status types:
- Version negotiation and unknown inputs:
- Redacted or private fields:

## External agent / MCP projection (if applicable)

Use the [detailed MCP adoption and audit template](mcp-adoption-audit.md) for a new or substantially changed integration.
- Canonical operation identity and wire names / compatibility aliases:
- Executable input/output models and generated projections:
- Intent, side effects, field meanings, and required authority:
- Static constraints vs live contextual values; authorized discovery operations:
- Supported MCP protocol versions, catalogue pagination and change/refresh behavior:
- Installed official operation documentation URL and generated contract version/digest:
- Safe error codes, field diagnostics, correlation and outcome semantics:
- Host-facing schema and textual fallback compatibility:
- Fresh-client evaluation without private source or hidden setup instructions:

## Reliability
- Idempotency scope and duplicate calls:
- Timeout-after-submit and reconciliation:
- Concurrent updates / stale versions:
- Rollback or compensating action:

## Verification fixtures
| Case | Fixture | Expected effect | Test |
| --- | --- | --- | --- |
| Valid | [input] | [outcome] | [test] |
| Unauthorized | [input] | Denied without effect | [test] |
| Duplicate | [input] | No unintended duplicate effect | [test] |
| Timeout/stale | [input] | Explicit error or recovery | [test] |
| Compatibility | [input] | [outcome] | [test] |
| MCP schema drift (if applicable) | [emitted vs executable vs docs] | Same contract or explicit incompatibility | [test] |
| MCP discovery and repair (if applicable) | [fresh client + invalid input] | Discovers target, corrects field, verifies effect | [test] |

## Changes
- Who approves?
- What must be tested on both sides?
