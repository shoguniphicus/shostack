# MCP validation versus host discovery — 10 December 2026

## Scope and evidence

Record an independent agent's read-only integration experience with an organizational knowledge service, following the operator's correction that the original assessment did not clearly distinguish validation from discovery and host exposure. This is a follow-up to [the 9 December contract and discovery record](2026-12-09-mcp-contract-and-discovery.md), not a claim that the previous standard needs redesign.

Evidence inspected: application capability and permission discovery responses, the actual host-visible tool definitions, successful knowledge-list/search/full-record calls, a natural-language paraphrase search, and the metadata returned with selected searches. The raw wire catalogue, deployed official reference, handler source, and negative validation/authorization tests were not inspected in this run. The public record deliberately omits product names, private record content, tool inventories, identifiers, operational configuration and source URLs.

## Observations and corrected interpretation

| Layer | Observed | Supported conclusion |
|---|---|---|
| Host-visible input contract | Required fields, types, formats and bounds were explicitly described. A revision operation also described a governance restriction. | Static input requirements were clear for the inspected operations. |
| Positive execution | Valid read requests returned relevant records and full-record details. | The tested happy-path retrieval worked. |
| Runtime validation and authorization | No deliberately invalid input, denied mutation or handler-level test was performed. | Enforcement is **not tested**, not failed or ambiguous. An advertised schema is not proof of runtime enforcement. |
| Application capability discovery | Capability and grant metadata advertised additional operations, but no matching callable definitions or documented invocation route were visible to the agent in this host session. | A host-visible invocation-discoverability gap was observed. Whether it originates in server catalogue, authorization, host filtering/translation or another compatibility layer remains unverified. |
| Retrieval descriptions | A tool description and returned retrieval metadata disagreed on the availability of semantic search. A paraphrased query still returned a relevant first result. | Description/runtime metadata inconsistency; useful observed relevance, not proof of a particular retrieval algorithm or measured accuracy. |
| Ontology/context | Selected searches included an ontology reference without its definition or an applicable purpose; other searches omitted the reference. The agent could not inspect its rules through the exposed surface. | Ontology discovery was partially observable; correct ontological reasoning, internal application and authority resolution were **not verified**. A reference or related-record match is not proof of typed reasoning. |
| Agent selection | Several overlapping retrieval operations were available; descriptions distinguished their scope, but the agent had to choose the initial route. | A default routing recommendation is an improvement hypothesis, not a demonstrated server defect. |

The initial assessment overgeneralized a discovery and interpretation problem as MCP ambiguity without first separating these layers. The operator challenged that wording. Correction: **input validation was clearly described; actual runtime enforcement was not tested; the concrete gap was the difference between advertised application capabilities and the host-visible invocation surface.** Do not conflate ontology metadata or domain governance with argument validation. Do not imply that a missing tool in a curated host catalogue is absent from the actual server. Avoid subjective numerical ratings without a predeclared rubric and measured denominator.

## Transferable rule

> Report the boundary of the evidence first. Distinguish declared capability, current grant, callable definition, static input contract, actual execution/validation and verified domain effect. Name the layer at which a discrepancy was observed, and leave its root cause open until isolated.

For an agent-facing assessment, report separately:

- **Advertised contract:** schema and field semantics as actually visible to the model; identify missing or conflicting guidance.
- **Reachability:** compare application capability metadata with the authorized server catalogue and the installed host's exposed definitions; identify a documented invocation route if one exists. Do not synthesize unsupported tool calls or widen authority.
- **Enforcement:** use authorized disposable fixtures to test invalid fields, cross-field rules, denied authority, revision conflicts and no unintended effects; report not tested when these were not executed.
- **Domain interpretation:** distinguish relevant retrieval, source authority, ontology availability, applicable constraints and demonstrated domain reasoning. Inspect the ontology definition and purpose where exposed, then use independent cases with expected outcomes before making a correctness claim.
- **Attribution:** compare original wire definitions, installed host projections and handler evidence before assigning remediation to server, host, adapter or documentation.

This supplements the existing [discovery engineering guide](../MCP-DISCOVERY-ENGINEERING.md), [MCP engineering standard](../MCP-ENGINEERING-STANDARD.md) and [adoption audit](../../starter/templates/mcp-adoption-audit.md). Their contract parity, unsupported-host, negative-validation and fresh-agent cases already cover the required follow-up; no protocol or skill maturity change is justified by this one observation.

## Verification and remaining work

Observed: successful authorized reads, explicit static schema constraints, capability metadata, an invocation-exposure mismatch in the tested host, and a relevant paraphrased result. Unverified: raw server tool catalogue, deployed contract/reference parity, actual validation/denial behavior, whether an alternate supported invocation route exists, ontology correctness, and root cause of the exposure mismatch. Follow-up should compare catalogue and host projections before proposing changes to the server; only run mutating/negative cases in a suitably authorized test environment.

This working record preserves the refuted inference and the corrected finding. It does not contain private source material, change a source product, declare release readiness, promote a skill maturity level, or claim a formal benchmark.
