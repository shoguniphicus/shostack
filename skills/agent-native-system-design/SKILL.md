---
name: agent-native-system-design
category: operating
maturity: core
---

# Agent-native system design

## Intent

Build systems that AI agents can operate without receiving excessive authority or relying on fragile conversational context.

## Use when

- exposing business operations to agents;
- creating MCP tools;
- building autonomous/recurrent workflows;
- designing agent workspaces;
- separating human approval from machine execution.

## Core rule

> Give the agent a small, explicit, machine-readable capability surface backed by domain truth.

## Procedure

1. Define the agent's job in user-intent terms.
2. Expose only the capabilities required for that job.
3. Use stable schemas, enums, IDs and bounded result sizes.
4. Keep domain policy in services/config, not in prompt prose alone.
5. Make permissions and scopes explicit.
6. Provide self-describing tool schemas derived from executable validation, official operation-level documentation links and field-specific error semantics. Use [MCP tool-server design](../mcp-tool-server-design/SKILL.md) and [MCP tool discovery](../mcp-tool-discovery/SKILL.md) for MCP boundaries.
7. Make retries idempotent where actions can repeat.
8. Log consequential actions and skipped/blocked decisions.
9. Separate machine workspace/memory from canonical domain truth.

## Non-negotiables

- Do not expose admin tools to public/anonymous agents because scopes might hide them.
- Do not rely on an LLM to invent facts already represented by domain data.
- Do not require the agent to infer hidden lifecycle state.
- High-impact writes need explicit authority/guardrails.

## Verification

A fresh agent can discover and use the live surface correctly from its tool descriptions, schemas and official references without a private repository or privileged tribal knowledge. It can distinguish bad inputs from authorization failures, independently recover when safe, verify the effect, and cannot reach unrelated capabilities.

## Anti-patterns

- giant generic tool;
- prompt-only policy;
- raw database access;
- ambiguous free-form error text;
- an agent session becoming the only memory of a decision.

## Deep-dive heuristics

- Apparent locality is not authority; identity and capability must survive proxies, UI rewrites and transport changes.
- Make execution mode explicit so an agent can observe, simulate, stage or execute without ambiguous side effects.
- Separate **decision authority** from **execution mechanics**; a worker should not re-invent the decision it was asked to carry out.
- Give agents machine-readable blockers and recovery conditions rather than vague "try later" prose.

## Evidence basis

- Observed across multiple production systems where AI agents operate through explicit, permission-bounded capabilities rather than raw infrastructure access.
- Reinforced by implementation and tests covering authentication, lifecycle state, audit trails and human authority boundaries.
- Source implementation details are intentionally omitted under [the disclosure policy](../../docs/DISCLOSURE-POLICY.md).
