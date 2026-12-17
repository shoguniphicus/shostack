---
name: knowledge-driven-development
category: operating
maturity: candidate
---

# Knowledge-driven development

## Intent

Make understanding and productive work accumulate together. A later agent should inherit the current problem, constraints, decisions, evidence, source identity and lessons without requiring the operator to reconstruct an earlier conversation. A knowledge harness complements version-controlled engineering; it is not a substitute for reading code, testing or exercising authority.

## Use when

- Starting or resuming substantial work that depends on earlier decisions, corrections or organizational knowledge.
- Turning changing business rules into executable behavior.
- Coordinating independent workstreams, integrating their results or changing agents/providers.
- Learning from a repeated failure, a material clarification or a disputed requirement.

For an isolated, self-contained task with no material history, do not require a knowledge-service round trip merely to follow this skill.

## Core rule

> Retrieve before reasoning, verify before relying, preserve what changes future work, and prove that the next session can continue.

Use [working-doc-driven development](../working-doc-driven-development/SKILL.md) for the evolving task record, [compound engineering](../compound-engineering/SKILL.md) to encode repeated lessons into reusable capability, and [SaaS delivery discipline](../saas-delivery-discipline/SKILL.md) for product delivery. This skill connects their outputs across sessions and workstreams; it does not create another implementation or approval system.

## Procedure

### 1. Recover the working context

- Discover the authorized knowledge-service capabilities and the exact project workspace; verify its identity, grants and callable operations. Read local agent instructions, the latest applicable handover, current source ref, open work, tests and deployed behavior when relevant.
- Retrieve requirements, decisions, prior discoveries, rejected alternatives and unresolved questions relevant to the task. Decompose compound questions into subject, policy, exception, time, identity and authority; follow up on missing facets instead of assuming the first search is complete.
- Read the actual records or source passages with revision and scope. Distinguish ordinary observations, operator instructions, inferred hypotheses, proposals and formally approved governing decisions. Resolve governing questions with their applicable scope, effective time and knowledge cutoff where supported.
- Reconcile knowledge with actual implementation. Source control owns code and commit history; executed evidence establishes test/runtime outcomes; the authorized knowledge system preserves institutional context and decisions. If sources disagree, identify the discrepancy and relevant revisions; do not silently choose by recency or relevance.

### 2. Convert understanding into a bounded contract

- Record the user-visible outcome, acceptance criteria, non-goals, current baseline, affected paths, authority and compatibility constraints.
- Turn retrieved business rules into explicit, typed behavior with source identity and applicable conditions. Do not invent missing prices, rules, permissions or exceptions. Validate that a resolved claim is about the requested subject and property and has the correct unit, scope, revision and authority before applying it. A successful lookup or high relevance score is not enough.
- Preserve transaction-time decisions where the contract requires it; distinguish them from current and historical knowledge. Clarify material uncertainty with the responsible operator; apply the attributed answer to the original operation without silently elevating a note into a governing decision.

### 3. Build, challenge and learn

- Implement through existing authoritative paths. Pin the baseline and expected regression cases before changing behavior. Verify the affected code and consumers, then run real checks for the new contract and inherited behavior.
- Challenge interactions, production-equivalent permissions, concurrency, scale, stale revisions, degraded retrieval, uncertain writes, conflicting evidence, replay, recovery and cross-scope isolation as applicable. Use disposable synthetic fixtures and bounded resources; never turn a production environment into a destructive test.
- Keep original expectations and failing evidence. A missing dependency or blocked test is not a pass. Bind outcomes to the exact tested source, configuration, environment and selected case IDs. Separate static, isolated, integrated and deployed evidence.
- When an incident or explicit correction yields reusable knowledge, capture it during the work. Encode repeatable failure classes in regression tests, canonical guards or runbooks rather than relying only on agent memory.

### 4. Allow divergence without losing continuity

- For independent workstreams, pin a shared baseline and separate objectives, changes, test inventories, evidence and handovers. Keep each branch or candidate recoverable; do not mutate the other's baseline.
- Before integration, read both actual implementations and decisions. Map shared contracts, transactions, dependencies, state ownership and assumptions. Individually passing suites do not prove compatibility.
- Reconcile through existing mechanisms, preserve inherited test IDs and expected outcomes, and add cross-workstream counterexamples for the discovered interaction. Re-run the combined suite on the exact integrated candidate; avoid double-counting shared tests. Keep release state separate from test state.

### 5. Preserve material learning and recoverability

- Search existing records before saving. Update or supersede the applicable record with its expected revision; preserve provenance, scope, uncertainty and prior history. Capture durable requirements, approved decisions, verified discoveries, rejected approaches, known failure modes and next steps. Avoid copying routine chat or every source file into the knowledge catalogue.
- Use version control for source; where an authorized evaluation requires storing source artifacts in a knowledge service, retain exact bytes or reconstructable patches, an ordered manifest, content hashes, baseline identity and access scope. Do not treat an index hit as proof that the original file can be recovered.
- Use an idempotency key with the exact request where supported; after an uncertain write reconcile the original receipt and payload before retrying. Verify saved record/revision or read back asset bytes and compare hashes. Report any unconfirmed save and retain a recoverable local checkpoint.
- Finish with the actual implementation/ref, tested baseline, commands and results, remaining risks, deployment state, decisions requiring authorization and next actionable step. Keep the current handover concise and point to historical detail rather than growing an unbounded narrative. Use the [knowledge continuity checkpoint](../../starter/templates/knowledge-continuity-checkpoint.md) in the private target project.

### 6. Prove the next session can continue

- Ask a new agent or isolated session to recover the project using only authorized project instructions, knowledge records and source/artifact references, without access to the original chat or expected answers.
- Verify it can identify the correct current revision, reconstruct and test the baseline, apply a new requirement, retain earlier constraints and preserve a new verified handover. Include an unrelated or stale high-relevance claim and an authority conflict.
- For a comparative claim, use the same model/settings, equivalent underlying historical inputs, budgets and task prompts, independently isolated sessions, held-out questions/tasks, frozen expected outcomes and blind scoring. Compare the normal native-memory/project baseline against the knowledge-enabled workflow; a standalone no-memory condition is optional. Measure correct deliverables, instruction adherence, repeated mistakes, operator clarification effort, evidence, latency and cost over successive tasks. Treat unauthorized disclosure and invalid governing actions as hard failures. Record actual runs, denominators and uncertainty; do not claim a speedup or causal learning curve from one continuous session.

## Non-negotiables

- No silent workspace substitution, privilege escalation, approval, merge, release or destructive operation. Obtain the appropriate authorization.
- Do not conflate saved assertions with governing truth, relevance with correctness, or source preservation with indexing, approval, successful execution or deployment.
- A knowledge outage is visible: continue only with authorized, verifiable evidence and safe scope; withhold authority-sensitive action if necessary. Never claim a write succeeded without a receipt/readback.
- Keep private evidence, identifiers, credentials, source-specific commands and domain details out of public skills. Never contaminate real business knowledge with synthetic test facts.
- Do not weaken original regression expectations to fit the candidate, and do not turn the developer's own test run into independent evaluation.

## Verification

A reviewer can identify the workspace and baseline, trace each material requirement to evidence and authority, inspect actual changes and test outcomes, distinguish blocked from failed checks, and recover the exact source and latest handover without the earlier conversation. For parallel work, verify both baselines and the combined interaction suite. For institutional-learning claims, demonstrate continuity on later tasks and report comparative results only when independently measured.

## Anti-patterns

- Asking the operator to repeat a settled decision rather than recovering its provenance.
- Retrieving everything once and declaring context complete; using an unrelated resolved claim as the requested rule.
- Automatically promoting each saved note, agent inference or correction to organizational policy.
- Preserving large histories without a concise current checkpoint, or copying source without a recoverable identity and manifest.
- Merging individually green branches without challenging their interactions; counting inherited tests twice.
- Claiming faster or better agents from growing test counts, shorter prompts or a demonstration with shared conversation history.
- Treating a tool outage or rejected write as successful preservation.

## Evidence basis

Observed in one multi-phase synthetic application exercise: iterative retrieval supplied missing requirements; historical revisions informed new transaction tests; two workstreams preserved separate source deltas and were integrated with additional adversarial cases. A later package was checked against its manifest and its combined regression suite rerun in a fresh temporary environment. Readback and handover records supported recoverability. The experiment also exposed wrong-subject resolution and unconfirmed indexing; safe consumers must validate identity and distinguish recoverability from discoverability. This is evidence of a useful development workflow in one system, not independent agent superiority, production qualification or cross-project repetition. Maturity remains **candidate**. Private product details are omitted under [the disclosure policy](../../docs/DISCLOSURE-POLICY.md).
