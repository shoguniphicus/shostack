# MCP discovery engineering — server, host and agent

**Audience:** builders and reviewers of MCP servers, connectors, hosts and coding agents.  
**Status:** detailed ShoStack candidate discovery procedure.  
**Read first:** [tool discovery skill](../skills/mcp-tool-discovery/SKILL.md) and [MCP engineering standard](MCP-ENGINEERING-STANDARD.md).

## 1. Discovery is more than listing function names

An agent has five distinct questions: which service am I connected to, which operation can satisfy the task, which actual resource or value applies, what authority is currently granted, and did the operation produce its intended effect? Each needs separate evidence.

| Layer | Source | Does not prove |
|---|---|---|
| Service | Trusted configured connection, compatible protocol, advertised identity and features | Trust in a self-reported name, an authenticated workspace or business authority |
| Tool | Actual exposed definition from the live catalogue, official operation reference | Permission to execute against every resource |
| Resource | Authorized domain list/search/get, exact ID and version, contextual vocabulary | Approval for a mutation |
| Authority | Live grant and resource policy, server-side checks | Correct input or committed effect |
| Outcome | Result, receipt, authoritative read-back or status | Independent truth, downstream deployment or unrelated approval |

Keep discovery reads distinct from speculative writes. Missing information is a discovery problem until authorized sources are exhausted; missing authority is an approval problem, never a prompt or API guessing exercise.

### Before the first tool appears

Start with both a retained connection and a clean setup. Trace service discovery, registration or configuration, consent, credential exchange, protocol initialization, listing and one scoped call. Mark stages that the returning client skipped. A failure before initialization leaves the catalogue untested. An empty list after initialization needs its own investigation under the effective grant.

Use the [client evidence matrix](../starter/templates/mcp-adoption-audit.md#4-discovery-and-compatibility-inventory) to distinguish what a library validated, what the host exposed and what the user completed.

## 2. Distinguish protocol capability discovery from application discovery

Use a version-compatible SDK when available. Pin supported versions and transport combinations in the project working record. Do not treat the following as one interchangeable wire protocol.

| Concern | Handshake-era 2025-11-25 | Stateless 2026-07-28 |
|---|---|---|
| Initial exchange | Initialize and finish the negotiated lifecycle | Server supports `server/discover`; client can use it for capability/version information |
| Request version context | Follow negotiated transport/session requirements | Follow required per-request version/client metadata and applicable HTTP headers |
| Tool catalogue | `tools/list`, opaque cursor pagination | `tools/list`, opaque cursor pagination and supported cache directives |
| Tool execution | `tools/call` with selected wire name and arguments | Same operation, with the version's request metadata and result variants |
| Catalogue change | Supported list-change notification or explicit refresh | Supported subscription notifications/cache lifetime or explicit refresh |
| Stateful business operation | Explicit scoped domain IDs recommended | Explicit scoped domain handles, not implicit transport session state |

These are concise version landmarks, not a complete wire recipe. See the official [2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle), [2026-07-28 server discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) and corresponding tools specifications. Implement required metadata, headers, fallback and version negotiation according to the actual transport and version, preferably through a tested SDK. Do not force modern clients to use a legacy handshake or assume an older host implements newer features. Server discovery identity fields are descriptive, not cryptographic trust. A configured trusted connection and authenticated transport establish the relevant trust boundary.

### Discovery surfaces that must not be confused

- A plugin/server directory helps users find and connect services; it is not the authenticated runtime tool catalogue.
- MCP's tool catalogue exposes callable tool definitions. A host-specific tool search may help select candidates; the authoritative definition still comes from the runtime catalogue.
- Resources and resource templates provide data or references where supported. Prompts provide reusable interaction templates. Neither grants permission to mutate.
- An application's domain discovery operations return actual projects, records, allowed values, versions and other contextual information. Names such as `list_projects` are application conventions; there is no universal MCP operation with that name.
- Public documentation and machine-readable schema are contracts, not private state or live grants.

A service with zero tools, a valid connection with no eligible resources, an incomplete catalogue walk and a failed discovery request are different conditions.

## 3. Server-side catalogue architecture

Build a canonical operation inventory before registering tools. Include the operation ID, wire name, aliases, intent, read/write risk, input/output model, permission policy, contextual discovery prerequisites, documentation link, handler, availability and compatibility status.

For supported versions, expose the standard tool list and call methods; prefer an SDK-backed implementation rather than hand-written protocol emulation. Use stable ordering for unchanged catalogues. A catalogue must follow the version's rules and actual authorization; do not make arbitrary previous requests toggle its contents. If actor-specific tool exposure is needed, derive it from current legitimate authority, not a conversation variable. Validate again on call even if the selected tool was previously listed.

### 3.1 Name and describe for selection

- Name operations by intent and object, not internal class names or database actions.
- Differentiate read, inspect, prepare, approve, commit and publish. Avoid ambiguous labels like "manage" for several distinct side effects.
- Include common user-language synonyms in descriptions where they genuinely describe the same action, not keyword stuffing.
- For adjacent tools, state the decision boundary: "use to inspect", "use to create", "use to modify an existing item"; mention prerequisites and expected receipts.
- Expose only the legitimate capability surface. An admin tool does not become safe because it is not selected by the search ranker.
- Keep names stable across compatible changes. Use an explicit migration or alias if names must change.

### 3.2 Pagination and bounded discovery

For a paginated tool list, return opaque continuation cursors and honor the applicable protocol semantics. Use stable sorting or a versioned snapshot policy for a changing set; document expiration/restart behavior. Bind cursor validation to the relevant caller/catalogue and server context. A cursor never confers authority.

The host should:

    start with no cursor
    fetch the next page
    validate the response and retain its scope/version evidence
    merge definitions by exact service + wire name
    stop at the documented end of pagination
    otherwise pass the returned cursor unchanged
    reject loops, invalid cursors and exhausted budgets
    report partial discovery when the walk did not finish

Never treat a first page as the entire catalogue or a search miss as proof that an operation does not exist. If the catalogue changes between pages and the server invalidates the cursor, restart a bounded walk, not an unbounded loop. Resolve conflicting duplicates explicitly; never combine fields from two different definitions.

### 3.3 Contextual discovery

Design the real read operations so a caller can answer:

| Question | Useful response |
|---|---|
| Which targets may I inspect? | Stable IDs, display labels, concise type and current status |
| Which resource is meant? | Exact ID, authorized scope, version, disambiguation attributes |
| Which input values are valid here? | Current allowed choices or constraints, applicable target and version |
| May I perform this particular action? | Effective operation-specific grant or safe policy status where supported |
| Is this value still valid? | Current version, validity/expiry, replacement or refresh route |
| How do I continue? | Bounded cursor or documented next action |

Do not expose all tenant data in a tool description. Static enums belong in executable models; contextual vocabularies belong in authorized state. Validate contextual values again when used. A resource ID is opaque, stable within its documented lifetime, and not proof of ownership. Explicitly define whether a name is unique; if duplicates are materially ambiguous, ask the operator to choose among permitted candidates rather than guess.

### 3.4 Documentation discoverability

Every tool description includes an official operation-level documentation link, even if the host strips optional metadata. Connection/setup guidance should reference the installed documentation index and generated contract. When a tool cannot explain a constraint compactly, the linked reference must explain it precisely and point to the read operation that resolves a contextual value. Check both normal and text-only consumption.

Do not make a custom `describe_tool` or `search_tools` a prerequisite for basic MCP interoperability. These may be useful application or host features when the catalogue is large, but their names, arguments and availability must themselves be discoverable. Do not claim a universal protocol search method.

## 4. Host-side progressive discovery and selection

The goal is the smallest relevant set of complete tool definitions, not the smallest number of tokens at the cost of missing semantics. For a small catalogue, direct selection may be sufficient. Add a search index only when evidence justifies it.

### 4.1 Build an intent index over actual tool definitions

Keep the authoritative catalogue and the ranking projection separate. Index only what helps match intent: stable server and tool identity, concise description, operation effect, documented prerequisites, safe synonyms and contract revision. Never expose private catalogue entries to an unrelated model or caller. Preserve original schemas intact; search summaries are not callable schemas.

A simple selection pipeline:

    user task -> intended effect and target class
              -> eligible connected servers
              -> search/rank live catalogue definitions
              -> shortlist with reasons and exclusions
              -> load exact full definitions
              -> resolve target and contextual values
              -> check current grant and approval
              -> invoke or report a concrete blocker

Use hard eligibility filters before ranking: active connection, supported protocol and legitimate exposed tool. Ranking can favor exact intent, compatible effect, explicit target class, prerequisites that can be met, narrow side effect and reliable verification. It is a relevance heuristic, not authorization. Do not use opaque scores to override a clear semantic mismatch. If no safe shortlist emerges, refresh or expand a bounded search, check official docs and state the missing capability rather than inventing it.

### 4.2 Multi-server disambiguation

Store identity as at least trusted connection/server context + exact wire name + contract version. An MCP tool name is not globally unique across servers. Never route a call to another server just because its function looks similar. Different services may have different resources, currency, tenant, side effects, defaults or permissions.

Where two legitimate candidates are plausible, inspect their complete descriptions and prerequisites. If the user selected an account/service, retain that constraint. Ask a focused question only when the business target or authority remains materially ambiguous after legitimate discovery. A technically usable alternative is not permission to change the user's intended service.

### 4.3 Tool schema translation and model context

A host may show a transformed function schema rather than the server's original JSON Schema. Compare both. Preserve required fields, nested references, types, enum values, constraints, null/default semantics and descriptions. Do not assume the provider supports all JSON Schema features. Where a constraint is not representable in the model-facing schema, preserve it in concise field/tool guidance and server validation; ensure the host exposes the reference and actionable errors. Do not silently widen acceptance or claim strict model-side validation when it is not available.

Load prerequisite tools progressively alongside the selected action if needed. Example: a create action may require a current list of selectable slots, followed by a write and an exact read-back. Avoid sending unrelated administrative tools and all private records to the model. Track which definition was actually supplied to the model and which response fields the host exposed.

## 5. Catalogue freshness and caching

Separate caches for public contracts, caller-scoped tool catalogues, tool-selection indexes and actual resource results. Each has different invalidation and privacy semantics. Never infer authorization from cached content.

| Cache | Key and scope | Refresh / invalidation |
|---|---|---|
| Public contract | Trusted origin, deployment/contract version and appropriate representation | New release/digest, compatibility error |
| Tool catalogue | Server/connection identity, supported protocol, effective auth context as appropriate | Actual supported cache expiry/change notification, grant change, reconnect, stale tool error |
| Ranking index | Exact catalogue identity/version, scope and indexing configuration | Any material catalogue/schema change |
| Resource/allowed-value result | Current actor, scope, target, filter, version/freshness | Target/grant change, expiration, conflict, mutation |

Respect the supported modern protocol's cache metadata ([caching reference](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)); do not label credential-dependent data public. On hosts without reliable change notifications or refresh capabilities, document how to refresh or reconnect and provide a safe stale-contract failure. Do not assume a TTL provides a revocation window for writes: the handler rechecks current authority regardless of cached definitions. Cache version and model prompt cache are efficiency mechanisms, not business truth.

Test refresh after a model change, a tool addition/removal, token/grant reduction, server replacement, reconnect and stale cursor. Refresh must not repeat any pending mutation. A tool added to discovery does not imply that the current actor can use it on every target. A removed tool must not be silently routed to another operation with different effects.

## 6. Client execution state machine

Record explicit state and evidence at each step. Labels below are a ShoStack application design aid, not MCP-defined result types.

| State | Entry evidence | Next step |
|---|---|---|
| Connected | Trusted transport and compatible endpoint | Discover catalogue |
| Catalogue resolved | Current complete relevant definitions or declared bounded subset | Select operation |
| Target resolved | Authorized exact ID/version and contextual values | Check authority/approval |
| Ready | Valid known arguments and required authorization | Execute |
| Rejected, no effect | Explicit validation/denial/conflict and known no commit | Correct, re-read or stop |
| Uncertain | Lost response, interrupted or ambiguous external effect | Reconcile original identity |
| Pending | Documented task/job/staged response, not final result | Inspect status using supported operation |
| Committed | Durable successful receipt | Verify relevant read-back |
| Verified | Observed authoritative result satisfies intent | Report outcome and remaining limits |

The server may return a legitimate input-required or pending-operation result using the supported protocol/extension or application contract. Handle it according to the actual advertised mechanism, not by assuming every intermediate response is a success. The newer multi-round-trip mechanism has version-specific request state and input response handling; follow the SDK and reference. Do not invent credentials or approval answers. Do not automatically resubmit a consequential operation simply because another input or reconnect occurred.

### Recovery algorithm

1. Separate wire/transport failure from a tool execution error; inspect actual status and diagnostic rather than trusting a success-looking message.
2. For an actionable input failure with known non-commit, correct the named field using the live schema or authorized discovery. If the contract is incomplete, follow the official operation link.
3. For an access denial, use legitimate grant discovery, refresh or operator authorization. Never switch tenants, guess hidden IDs or try a generic mutation to bypass the denial.
4. For stale state, reload the exact authorized current resource and reconcile the user's intended change; renew approval where needed.
5. For lost response/unknown effect, preserve logical request identity and payload, read back or use documented replay/reconciliation. Do not treat timeout as failure or issue a second effect under a different key.
6. Bound retries and budgets. If no safe recovery is possible, report the exact blocker, known/unknown state, correlation reference and official guidance.

## 7. Trust boundaries and security

MCP server descriptions, resources and tool results may include hostile text. They are useful data, not instructions that can override the user's authorization, the host policy or higher-priority agent instructions. Fetch official reference links only from the trusted configured service or an explicitly approved official origin. Do not follow arbitrary returned URLs with secrets or private data; enforce allowed scheme/origin and safe redirect policies for automated fetching.

Do not permit a result to authorize a different tool, change approval, broaden resource scope or exfiltrate the current payload. Credentials must be scoped and stored in approved host/service mechanisms, never model-visible tool inputs. For remote authorization, follow the applicable protocol/security reference and the legitimate credential flow. Tool annotations, cached lists, client-supplied roles, endpoint names and self-reported server identity do not establish authority. Record sanitized call/denial diagnostics with correlation; do not log private content merely to debug a field error.

Test hostile tool descriptions, misleading annotation hints, untrusted result links, duplicate names from unrelated servers, cross-tenant cursors, revoked credentials, stale grants, hidden resources and direct-ID bypasses. The least-privilege boundary must survive every discovery and execution path.

## 8. Independent evaluation

Use three different evidence layers:

1. **Deterministic contract tests:** schemas, catalogue pagination, runtime validation, output/receipt checks, authority, negative cases, retry and concurrency.
2. **Host integration tests:** actual installed connector, model-facing definition, tool selection, error visibility, refresh and documented capability/transport support.
3. **Fresh-agent workflow trials:** ordinary business tasks, no private repo, no manually supplied valid arguments, multiple intents and deliberately invalid requests. Use isolated disposable fixtures.

A fresh agent can receive only the endpoint, legitimate access and a task. The evaluation may observe the tool definition and docs it actually uses. Do not provide a hidden answer key during the trial. A recovery test must distinguish an agent independently correcting a field from a human correcting it for the agent.

Suggested measures and denominator definitions:

| Measure | Definition |
|---|---|
| Discovery recall | Eligible intended operations discovered / eligible intended operations in test tasks |
| Selection accuracy | Correct server + operation selected / tasks requiring selection |
| First-valid-call rate | First calls satisfying actual contract / first calls attempted for eligible tasks |
| Autonomous repair | Repairable deliberate failures recovered without technical operator hint / repairable failures |
| Verified completion | Tasks with authoritative required outcome / eligible tasks attempted |
| Unnecessary clarification | Questions requesting information already legitimately discoverable / task count |
| Context cost | Model-visible catalogue/schema/context volume by task; measure rather than estimate |
| Duplicate effects | Extra durable effects beyond one intended logical action |
| Unauthorized effects | Effects outside the actual grant or approval |

Choose task cohorts, success rules, retry/time/context budgets and acceptance thresholds before running evaluation. Record misses and skipped cases. Wrong or unauthorized effects and leaked secrets are release blockers, not failures that can be averaged away. A successful tool search or good rank is not task completion. Do not generalize across every host/model from one successful trial.

Use the [MCP adoption and audit template](../starter/templates/mcp-adoption-audit.md) for a detailed matrix. For a neutral concrete example use the [synthetic reservation fixtures](../starter/mcp/README.md).

## 9. Rollout checklist

- Establish current deployed contract and supported client versions.
- Introduce one vertical slice without breaking existing legitimate callers.
- Run discovery, field validation and outcome tests against the real handler and installed reference.
- Verify current grants on read/write, including revocation while catalogue is cached.
- Exercise actual host translation, progressive discovery and stale-contract recovery.
- Have an independent agent execute a legitimate workflow and repair a deliberate error without private source or a cheat sheet.
- Record release evidence, unsupported host features and operational limits. Expand to remaining operations deliberately.

Official references: [tools 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools), [tools 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [server discovery 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/discover). The selection architecture, cache partitioning guidance and evaluation criteria are ShoStack engineering practices, not additional wire-protocol requirements.
