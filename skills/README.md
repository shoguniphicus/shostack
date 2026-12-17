# ShoStack skills

A ShoStack skill is a **reusable engineering procedure backed by real implementation evidence**.

The public skill must remain useful after proprietary product details are removed.

Read [the disclosure policy](../docs/DISCLOSURE-POLICY.md) before adding or expanding a skill.

## Format

Each skill should answer:

- **Intent** — what capability this represents.
- **Use when** — triggers.
- **Core rule** — the shortest invariant.
- **Procedure** — how to execute it.
- **Non-negotiables** — what must remain true.
- **Verification** — what proves it was done.
- **Anti-patterns** — common tempting failures.
- **Evidence basis** — abstracted classes of implementation evidence, never a proprietary recipe.

## Promotion rules

Do not create a `core` skill because a phrase sounds good.

Promote only when either:

- the behaviour appears in three or more materially different systems; or
- it is an explicit cross-project invariant with executable implementation evidence.

Technology-specific capability may be valuable with one strong implementation; mark it `candidate` or `repeated` rather than inflating it.

## Deep-dive preference

Tests and failure handling often reveal more about engineering style than happy-path architecture.

When mining a source repo, look especially for:

- duplicate/retry behaviour;
- crash/torn-write behaviour;
- invalid transitions;
- permission bypass tests;
- stale/cache behaviour;
- concurrency races;
- degraded dependencies;
- redaction/audit behaviour;
- recovery and reconciliation;
- version/approval binding.

## Design goal

A coding agent that knows nothing about Sho should be able to read one `SKILL.md` and reproduce the engineering behaviour without learning how any proprietary source product is internally built.

## Product delivery synthesis

[SaaS delivery discipline](saas-delivery-discipline/SKILL.md) links existing methods into a full product change lifecycle. This newly packaged starter is a **candidate**, not a benchmarked commercial tool. Start with [the public templates](../starter/README.md).

## Knowledge continuity

[Knowledge-driven development](knowledge-driven-development/SKILL.md) requires a live authenticated knowledge MCP (reference provider: Singular Harness) and connects retrieval, verified implementation, durable learning and recoverable handovers across agent sessions and parallel workstreams. Check the activation gate before work; read-only or disconnected runs cannot complete the full cycle. Use the [continuity checkpoint](../starter/templates/knowledge-continuity-checkpoint.md) in the authorized private project. Its maturity is **candidate**; comparative agent effectiveness requires independent evaluation.

## Upstream discovery

[Idea-to-SaaS discovery](idea-to-saas-discovery/SKILL.md) turns a raw founder idea into revisable, evidence-aware product intent through the [Rites of Passage](../docs/RITES-OF-PASSAGE.md). The [starter pack](../starter/idea-to-saas/README.md) provides a private workspace for the interview. Maturity remains **candidate** until behavioral evaluation proves the packaged interviewer.

## Agent integration contracts

Use [MCP tool-server design](mcp-tool-server-design/SKILL.md) for model-derived, self-describing tools, deployed documentation links and actionable diagnostics. Use [MCP tool discovery](mcp-tool-discovery/SKILL.md) for the server/host discovery lifecycle, progressive schema loading, authorized target selection and independent client acceptance. A fresh agent should not need access to the private codebase. Discovery packaging remains **candidate** until independently exercised.

For implementation-level detail, follow the [MCP engineering standard](../docs/MCP-ENGINEERING-STANDARD.md) and [MCP discovery engineering guide](../docs/MCP-DISCOVERY-ENGINEERING.md). Use the [adoption and audit template](../starter/templates/mcp-adoption-audit.md) for real integration evidence and the [synthetic fixture](../starter/mcp/README.md) for an example contract.
