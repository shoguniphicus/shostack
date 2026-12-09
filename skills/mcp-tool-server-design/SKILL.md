---
name: mcp-tool-server-design
category: implementation
maturity: core
---

# MCP tool-server design

## Intent

Expose useful domain capability to AI clients through MCP without duplicating business truth, leaking internal authority, or forcing the model to infer hidden rules.

**Implementation reference:** [MCP engineering standard](../../docs/MCP-ENGINEERING-STANDARD.md), [adoption and audit template](../../starter/templates/mcp-adoption-audit.md), [synthetic example](../../starter/mcp/README.md). Read the reference when implementing or auditing a server boundary; the short skill is the operating entry point.

## Use when

- creating an MCP server;
- adding tools to an existing server;
- exposing an internal system to AI agents;
- splitting public and trusted agent capability surfaces.

## Core rule

> MCP is a capability adapter over domain truth — not a second business system.

## Procedure

1. Start from user/agent intents, not from every internal endpoint that already exists.
2. Separate caller classes with materially different authority; public, staff and automation surfaces need not share one registry.
3. Register only capabilities the caller may actually use.
4. Define typed inputs, bounded outputs, stable IDs and explicit error states.
5. Authenticate and authorize at the boundary; enforce scopes/capabilities server-side.
6. Dispatch through existing domain services or canonical application APIs.
7. Sanitize projections for the caller; read-only internal data can still be commercially or operationally sensitive.
8. Reuse the same domain contracts across HTTP/CLI/MCP when possible so surfaces cannot drift.
9. Bound pagination/result size and make retry/idempotency semantics clear for write tools.
10. Audit consequential actions and provide agent-facing reference/examples.

## Self-describing contract

A caller should be able to use a tool correctly from its advertised definition alone. The official operation reference is the next layer for complex semantics; actionable errors are the recovery layer. Private source access, a hand-written prompt or a separately installed skill must not be necessary to interpret a parameter.

Own each operation once in the domain boundary: stable operation identity, wire names/aliases, input/output models, field descriptions, authority, side effects, replay/revision rules and safe errors. Generate MCP schemas, REST/OpenAPI where applicable, installed reference and examples from those executable models. Keep transport adaptation separate from policy; equivalent semantics do not imply equivalent grants. Do not duplicate validators or invent a new registry when the existing core can own them.

Every exposed tool needs:

| Part | Requirement |
|---|---|
| Name and description | Stable, intent-oriented name; what it does, when to choose it instead of alternatives, read/write effect, prerequisites, success and important limits. |
| Input | Full model-derived schema: meaning of each field, required/optional/null/default semantics, types, ranges, formats, patterns, arrays, nested references, unknown-field policy and cross-field rules. |
| Value provenance | Fixed choices come from the model; context-dependent values from authorized discovery; free text is explicitly free text. Explain which tool supplies IDs, revisions or allowed values. |
| Authority | Effective actor, tenant/resource scope and required grant; check again at execution and commit. |
| Output | Typed, bounded structured results where supported, plus useful text; success, partial/stale data, pagination, version and durable receipt semantics. |
| Reference | Plain official HTTPS link in the description to the actual operation documentation; richer metadata may supplement it, never replace it. |
| Recovery | Explain invalid input, stale state, conflict, retry, unknown outcomes and how to verify completion. |

For example, a fictional service may call a write parameter `request_key`. Its description must say it identifies one logical mutation, not the user's instruction. If the executable model requires a UUID, advertise that exact format, enforce it server-side and provide a valid synthetic example. Reuse the original key and equivalent payload after an uncertain result. Do not prescribe UUIDs (or any particular length) for every service; derive the rule from its real validator. Do not copy source-system parameters into public examples.

## Official installed reference

- Publish a stable documentation index, an operation-specific reference and machine-readable contract from the deployed version (e.g. the service's public documentation origin). Link the specific operation from its tool definition and errors; support self-hosted origins and safe canonical links.
- Include executable field schemas, usage, side effects, prerequisites, examples, output meaning, recovery, compatibility and related discovery tools. Essential text and schema should be retrievable without a private repository or JavaScript-only rendering.
- Validate examples against the real models and test their handler behavior. Distinguish synthetic fixtures from actual receipts.
- Expose a safe build/contract version or digest, and check deployed docs, actual tool list and validators for drift. Public reference describes possible operations, not live grants or private vocabulary.
- Keep docs access independent of privileged business data. Do not disclose restricted IDs, tokens, sensitive payloads or private tool inventories. Where an operation itself is sensitive, use a properly scoped reference rather than exposing its existence publicly.
- Keep the companion skill for workflows, reasoning and orchestration; do not hand-maintain parameter rules in skills or agent instructions.

## Actionable failures and safe recovery

An invalid field is not a permission failure. Preserve transport/protocol errors separately from tool execution errors; use the applicable MCP version's error representation. Where supported, give tool failures structured diagnostics and a concise human-readable fallback that a model can use even if the host discards metadata.

A safe diagnostic should identify the operation, stable category/code, safe field path and violated rule, relevant allowed constraints, recovery action, known/unknown mutation outcome, correlation ID and documentation link. Generate the constraints from the authoritative contract. Never echo a secret, raw private payload, stack trace or forbidden resource identifier.

| Failure | Recovery |
|---|---|
| Invalid argument / missing field | Correct the indicated input after a definitive non-committing rejection. |
| Authentication / insufficient authority | Refresh legitimate credentials or discover grants; no scope guessing or bypass. |
| Hidden / missing resource | Keep existence indistinguishable where required; use authorized discovery. |
| Stale version | Retrieve the authorized current revision and reconcile intent. |
| Key reused for different mutation | Resolve the original logical operation; do not overwrite its identity. |
| Rate limit / unavailable dependency | Bound retries and respect documented retry intervals. |
| Unknown completion | Reconcile or replay the original key and payload if contract guarantees that is safe. Never manufacture a new mutation identity to hide uncertainty. |

A rollback alone does not prove an external side effect did not occur. Report outcome only from durable evidence. Preserve redacted correlation information even when the mutation is rolled back. See [idempotent recovery](../idempotent-recovery-and-reconciliation/SKILL.md) and [privacy-aware observability](../privacy-aware-observability/SKILL.md).

## Tool discovery is part of the interface

Design the server and host together around [MCP tool discovery](../mcp-tool-discovery/SKILL.md): standard protocol listing, version-compatible discovery and pagination, explicit resource and authority resolution, deterministic scoped catalogues, progressive context loading, freshness checks and safe tool selection. Registration or tool-name discovery alone is not authorization or proof of execution.

## Expanded release gate

For each operation, check actual advertised inputs against the runtime validator, including nested inputs, omitted values, boundary lengths, patterns and invalid values. Compare output/receipt schema to real responses and test malformed arguments, missing fields, genuine access denial, foreign resources, revocation, stale versions, duplicate/replay conflicts and transport loss. Run both protocol and domain-level tests under equivalent grants without broadening authority.

Verify deployed official links, valid examples, machine-readable contract, and actual host-translated tool definitions. Test a client that only receives names, descriptions, schemas and text results. A fresh external agent should complete a legitimate read/write journey, diagnose a deliberately invalid input, discover an allowed value from live context, recover without duplicate effects and verify the result, using only legitimate credentials and official references. Use disposable fixtures; never use live business data as a test sandbox.

Measure first valid call, successful discovery, autonomous repair, unnecessary operator clarifications, duplicate effects and verified outcomes. Record model/host/protocol version, tested contract digest, cases and failures. A schema match, passing mock, source change or merged PR is not independent deployed-client acceptance.

## Non-negotiables

- "Read-only" does not mean "public-safe."
- Do not register dangerous/admin tools and rely only on discoverability tricks to hide them.
- An MCP tool should not invent facts already owned by a graph, catalogue, policy kernel or database.
- The model should not be the only enforcement point for permissions or state transitions.
- A thin transport may reuse a trusted API, but only when the security and projection boundary truly matches.

## Verification

A tool audit can answer:

- Which caller is this for?
- Which domain service owns the truth?
- What exact capability/scope is required?
- What fields are intentionally excluded?
- How are invalid/ambiguous inputs represented?
- Can the same action bypass domain rules through another MCP path?

## Anti-patterns

- exposing the entire REST surface one endpoint per tool;
- giant `run_anything` tools;
- prompt-only authorization;
- tool implementations with their own shadow database;
- raw internal IDs/rankings/notes leaking because they were convenient to return;
- embedding an LLM inside the server to re-reason structured domain truth unnecessarily.

## Deep-dive heuristics

- Model trust at the MCP boundary itself; never rely on apparent network origin supplied by a proxy or local UI.
- Separate safe read capabilities from mutating capabilities so observability can remain available during enforcement failures.
- Audit tool calls without storing secrets or unnecessarily copying user payloads.
- Test that an unauthorized caller cannot reach a write through an alternate generic tool.

## Evidence basis

- Observed across independent MCP implementations that keep domain truth outside the protocol adapter and enforce capability boundaries server-side.
- Reinforced by authentication, input validation, safe projections, bounded capabilities and transport-parity tests.
- A real agent-facing validation mismatch and misleading rejection motivate the strengthened self-description, discovery and recovery gates. The remediation candidate and independent external-client acceptance are distinct; do not infer that every existing MCP surface already meets the new gates.
- Source implementation details are intentionally omitted under [the disclosure policy](../../docs/DISCLOSURE-POLICY.md).
