# MCP contract and discovery — 9 December 2026

## Scope and evidence at start

Operator requests a reusable ShoStack standard for proper MCP tool design and discovery. Extend the existing MCP implementation skill; introduce a focused discovery procedure, link it into the agent-native and contract-first skills and make it available to the starter. No product-specific implementation, endpoint inventory or private incident payload belongs here.

Baseline: main and long-lived dev are identical at 6f3b0512ae3ef34b6b9f371f504f1d4803285dc4. Reviewed repository read order, disclosure/evidence rules, existing MCP, agent-native, contract-first and idempotent-recovery skills, skill index and starter templates. Existing MCP skill is core; the new discovery packaging is candidate until its end-to-end independent evaluation is observed.

## Observed versus generalized

An authorized agent-facing write was rejected because an opaque operation identity field had stricter runtime validation than its advertised schema and its intended semantics were not described. A generic denial obscured the validation cause. Source inspection established the validation discrepancy; successful later retrieval did not establish the original mutation's historical server trace. A source-level remediation candidate already exists, but its deployed independent-client acceptance remains open. These facts justify a contract and recovery requirement, not a production-readiness or cross-project proficiency claim.

Generalized lesson: the public contract must make intent, types, constraints, authority, recovery and documentation discoverable without access to private source code. Treat tool discovery, resource discovery and execution authority as separate evidence. Use the same domain contract to generate every projection; test the actual model-facing client representation rather than relying only on repository schemas.

## Plan

1. Expand the MCP design skill with executable-contract, documentation, diagnostics and verification rules.
2. Add a linked discovery skill covering version-compatible protocol discovery, deterministic scoped listings, progressive discovery, caching, runtime context and safe selection.
3. Integrate the requirement into the README, related skills and starter contract; record verification and limitations.
4. Use the existing dev branch and reviewable PR, preserving main until promotion.

Protocol references checked: [MCP tools (2025-11-25)](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) and [MCP tools (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). Version-specific transport and discovery features must follow the supported protocol; no requirement to upgrade every existing client.

## Changes made

- Expanded the existing core MCP tool-server design skill with self-describing model-derived contracts, official installed operation references, typed results, actionable diagnostics and fresh-client release gates.
- Added the candidate MCP tool discovery skill with server/client procedures: supported protocol versions, complete paginated catalogue, stable names and semantics, resource and grant discovery, progressive selection, scoped caching/refresh and safe recovery.
- Linked both skills from the README, skills index, agent-native design, contract-first boundaries and delivery system. Updated the starter instructions and optional MCP boundary template so future coding-agent tasks inherit the gate.
- Kept the example generic. No source product's endpoint, identifier, payload, code, URL or private workflow is published. The existing core maturity is retained on prior evidence; the additional discovery package is not represented as proven operationally.

## Verification before promotion

Read back all 11 changed Markdown files on dev. Compared dev to main: only the expected documentation/skill/starter files changed and dev had no divergent main commits. The recursive tree was complete. All 72 relative Markdown links resolved to repository paths. Both skills contain the required sections and expected maturity; both indexes, starter instructions and boundary template reference the new requirements. A targeted disclosure screen for private source names, addresses, identifiers and the incident payload found no matches; manual review kept the technical lesson generic.

These are documentation/link/structure and scope checks, not an executable MCP implementation test, independent agent benchmark or deployed product verification. The standard requires those proofs in adopting projects. No source products, runtimes or credentials were changed.

## Detailed reference extension — 9 December 2026

The operator requested substantially more implementation detail after the first skill update. Baseline: main and dev identical at a3471ef2983dcc400efc31c52dd37895578b9bcf. Keep the short SKILL.md files as operational entry points and add detailed linked reference guides, a neutral synthetic contract fixture, and an adoption/audit template. Verify against the official MCP specifications dated 2025-11-25 and 2026-07-28, including the modern server/discover method, cache metadata, supported lifecycle and tool errors. Separate protocol requirements from ShoStack recommendations. The examples are authored synthetic fixtures, not private source extracts; no runtime implementation or higher maturity claim follows from this documentation extension.

### Detailed extension delivery and verification

Added two implementation guides (5,850 whitespace-delimited words combined), a 47-case adoption matrix, synthetic tool definition and input/output fixtures, and a reproducible offline checker. Linked the guides through both skills, the README/index, AGENTS.md and starter templates. Retained the prior maturity labels.

Protocol references were opened and checked, including the official 2026-07-28 discovery and cache references. The guides distinguish older handshake clients from stateless discovery, and protocol-defined features from optional application/host conventions. No source-product implementation is reproduced.

Verification: dev compared against main with no divergent main commits; 16 intended files changed, all 95 relative links resolved in the complete repository tree. All 47 audit case IDs were unique. Targeted disclosure screen found no private source identifiers or incident payload. The two synthetic JSON files and checker were reconstructed in a temporary local directory and their Git blob hashes matched the actual repository files. Ran python check-fixtures.py there with jsonschema 4.26.0: 19/19 static fixtures passed (3 valid and 13 invalid inputs, 1 valid and 2 invalid outputs). Both schemas passed Draft202012Validator.check_schema. No actual MCP server, authorization, transport, domain mutations, installed documentation, model-facing host translation or independent agent benchmark was tested. The 47-case audit matrix defines future tests, not results. No source-product runtime changes.
