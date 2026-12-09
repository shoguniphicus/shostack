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
