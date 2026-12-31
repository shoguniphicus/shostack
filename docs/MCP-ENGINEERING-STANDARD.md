# MCP engineering standard — designing tools agents can actually use

**Audience:** API/MCP engineers, coding agents, integration architects and independent reviewers.  
**Status:** reusable ShoStack engineering requirements and proposed verification procedure, not a reference server or proof that any product satisfies them.  
**Read first:** [MCP tool-server design skill](../skills/mcp-tool-server-design/SKILL.md). For host-side selection and discovery see the [discovery engineering guide](MCP-DISCOVERY-ENGINEERING.md).

## 1. Design objective and scope

A fresh agent with a legitimate connection and a business instruction must be able to discover the relevant operation, construct valid arguments, identify its authority and target, execute, recover from ordinary mistakes and verify a durable outcome. This is an interface quality requirement, not a claim that a language model is infallible. The agent should not need private source code, hidden tribal knowledge, a manually injected parameter cheat sheet or the original developer.

Three cooperating layers make this possible:

1. **Definition:** concise descriptions, complete machine-readable constraints and input/output semantics at tool discovery time.
2. **Reference:** operation-specific official documentation and generated installed contract for details and examples that do not fit the model context.
3. **Recovery:** actionable safe diagnostics plus reconciliation and inspection of actual outcomes.

A separately downloadable skill is valuable for workflow reasoning, but the tool must remain usable without it.

## 2. Choose the operation boundary before writing the adapter

Start with tasks, not HTTP endpoints or database tables. Inventory each user intent, legitimate actor, business invariant, source of truth, approval, side effect, result and failure mode. Identify which steps are independent operations and which form one atomic business action. Preserve meaningful distinctions (read, propose, preview, commit, publish, cancel, compensate).

| Design decision | Good default | Review question |
|---|---|---|
| Granularity | One coherent business action per mutation | Can a partially executed multi-call sequence violate an invariant? |
| Naming | Stable verb + domain noun | Can two similarly named tools be distinguished by their descriptions and effects? |
| Read vs write | Separate operations | Can the caller inspect or preview without creating state? |
| Composite action | Use one canonical service for the transaction when appropriate | Does the tool merely orchestrate existing approved domain behavior? |
| Bulk changes | Bounded input, explicit target, all-or-nothing or clear per-item semantics | What happens on the Nth failure, cancellation or retry? |
| Preview | Read-only or explicitly staged state with a named expiry | Is preview mistaken for approval or execution? |
| Long operation | Document initiation, observable status, completion and cancellation | Can the caller lose the connection and still reconcile? |
| Privileged action | Narrow capability and exact approval scope | Can a generic tool bypass this gate? |

Prefer existing domain operations. Do not mirror every REST endpoint, expose arbitrary command execution merely for convenience, or make a model reproduce deterministic business rules. A generic tool that switches behavior through an opaque action string is especially difficult to discover and govern; use distinct intent-oriented operations when effects or grants differ materially.

## 3. One operation contract, multiple projections

Keep these concerns separate:

- **Domain:** invariants, permissions, versions, resource identity, state transitions, mutation transaction, recovery and durable receipt.
- **Contract definition:** stable operation ID, aliases, executable input/output models, descriptions, contextual prerequisites, safe errors, examples and documentation identity.
- **Adapters:** protocol parsing, authenticated actor resolution, transport framing, size limits and response representation.
- **Projections:** MCP tool definitions, REST OpenAPI, public reference, SDK artifacts and example checks.

The authoritative model should live with the operation it constrains, not in a copied documentation table. A schema is a projection of actual validation, not a substitute for it. Contextual policy may depend on database state and is still enforced by the shared domain core.

Illustrative language-neutral registry record (metadata shape is a ShoStack example, not MCP wire format):

    operation_id: reservation.create.v1
    wire_names: {mcp: create_reservation, rest: project-selected-route}
    input_model: CreateReservation
    result_model: ReservationReceipt
    permission: reservation:create
    side_effect: create
    prerequisites: [discover_bookable_slot, resolve_current_actor]
    idempotency: one logical request per actor/scope
    errors: [validation, unavailable_or_denied, conflict, unavailable]
    docs_slug: create-reservation
    implementation: existing domain operation

Bind aliases to the same operation only when domain effects, omission/default semantics, versioning and receipt replay are equivalent. Otherwise document a distinct contract or migration, not a misleading alias. Do not put secrets or private policy state into a public registry.

Pipeline:

    Executable operation model + semantic metadata
        -> validate actual requests
        -> generate MCP inputSchema / outputSchema
        -> generate HTTP schema where applicable
        -> generate official installed field reference
        -> generate and validate example fixtures
        -> compare real adapter behavior and receipts
        -> publish compatible artifacts from one build

Store explicit contract identity/version and a deterministic digest of relevant public definitions. Define normalization, ordering and digest coverage. Treat a digest as a drift signal, not authentication or permission. Keep grant-specific listing identity separate from the public contract digest. A public template can contain possible tools without claiming they are currently authorized.

## 4. Minimum information for every tool

### 4.1 Tool description

Use a concise, intent-first description. State the effect and target, when to choose this rather than a related tool, the important prerequisites, how success is recognized and where to read the official reference. Include the actual official operation URL as ordinary text. Optional richer metadata is supplementary.

Recommended ordering:

    Purpose / effect.
    When to use and when not to use.
    How to discover the required target and contextual inputs.
    Important authorization, limits, version/retry behavior.
    Success and related follow-up.
    Official reference URL.

Do not let descriptions become a copy of the entire handbook. Put essential decisions in the description, parameter detail in the schema, and extended scenarios in documentation. Use the same description meaning across host-translated definitions.

### 4.2 Field-level contract

| Property | Required engineering treatment |
|---|---|
| Meaning | Explain what the field represents in the domain; distinguish user text from execution identity. |
| Provenance | Say whether supplied by user, generated by client, returned by a discovery tool, or server-derived. Never ask the model to invent server-owned values. |
| Type | Exact accepted JSON type and coercion policy; explicitly test strings vs numbers, booleans vs integers. |
| Presence | Required, optional, omitted, explicit null, empty value, defaults; describe patch/replace behavior. |
| Range and length | Both bounds; explain units, Unicode/code-point vs byte limits if relevant; separately enforce storage/transport limits. |
| Pattern and format | Advertise the real accepted pattern and format semantics; validate formats explicitly if not enforced by the validator. |
| Fixed values | Generate enums and descriptions from the authoritative model. |
| Dynamic values | Identify the authorized list/search/get operation; describe scope, applicability, expiry and revisions. |
| Arrays/maps | Item schema, item bounds, duplicate policy, order semantics, maximum keys and unknown fields. |
| Nested objects | Complete definitions and references; test actual reference resolution in the supported schema dialect and host. |
| Cross-field invariants | Model and describe dependencies, mutually exclusive inputs, required combinations and contextual rules. |
| Sensitive input | Keep credentials out of model-visible arguments; document redaction and trusted transport. |
| Compatibility | Explicitly document accepted aliases, migration and deprecation; avoid silent interpretation changes. |

In an edit operation, for example, omitted description might preserve the prior value, null might clear it, and an empty string might be invalid. Never assume these are equivalent. Compare actual runtime behavior, not just a schema snapshot.

### 4.3 Output contract

Specify whether a result is a page, snapshot, preview, proposed change, partial result, committed receipt, pending external operation or completed effect. For read results include identity, current version or freshness as applicable, provenance, limits and continuation. For writes return the exact target and committed revision/effect, operation identity, timestamp or durable receipt, and a safe verification route. Receipt success must not imply independent business approval, external deployment or source truth beyond its scope.

Publish a structured result schema where supported and validate real results; also provide a useful text result for hosts that do not expose structured fields. An error should not masquerade as a success object. Choose either an explicitly documented discriminated schema for result variants or a protocol-compatible tool-error path; test how the selected SDK treats output validation on errors. Never invent protocol fields for business state without documenting the application-level envelope.

### 4.4 Annotations and confirmation

Use supported read-only, destructive, idempotent and open-world hints honestly. Such hints assist selection and UI, but are not security controls. Actual operation effects, permission checks, approval policies and transaction rules are enforced by the server. A high-impact write may require a separate preview, exact approval, expiration or version fence. Binding approval to an old version must not authorize a newer one.

See the [synthetic example](../starter/mcp/README.md) for a concrete contract and valid/invalid fixtures. Its field names and limits are fictional, not universal MCP requirements.

## 5. Official documentation as a deployed interface

Each project should expose a stable documentation index, operation reference pages and a machine-readable generated contract at its configured official documentation origin. These are application conventions, not reserved MCP protocol paths. A self-hosted deployment should generate its own usable links; configure a trusted canonical origin rather than trusting arbitrary incoming host headers.

### Suggested reference structure

| Reference | Content |
|---|---|
| Getting started | Supported clients, connection/authentication setup, supported versions, discovery and authority. |
| Operation index | Search by user intent, operation effect and safe public capability; group by connector or authority only as appropriate. |
| Per-operation page | Purpose, prerequisites, schema, field semantics, request/result examples, errors, verification and related discovery operations. |
| Machine-readable contract | Installed definitions, version/digest, safe compatibility aliases, docs pointers and schema dialect. |
| Error catalogue | Stable codes, meanings, safe field diagnostics, known/unknown outcome and allowed recovery. |
| Changelog | Added, changed, deprecated or removed operations; version-specific guidance. |

The documentation URL in each definition and error must resolve to the matching operation or exact scoped equivalent. The reference must provide essential content in retrievable HTML/text or JSON without requiring repository access or a JavaScript-only interface. Machine clients must not depend on visual UI interactions to discover constraints.

Public contract pages expose only allowed templates, never private tenant-specific resources, live grants, credentials or raw examples copied from real data. Sensitive operation references must themselves be scoped appropriately. Provide safe generic help when an actor cannot see the protected reference. Treat example values as synthetic. Validate links, content type, response status, version and semantic correspondence on the deployed origin, not just source link existence. Cache only according to appropriate access scope; test reverse proxies and CDN boundaries.

## 6. Diagnostic contract: classify, explain, recover

Separate:
1. Authentication/transport/protocol framing failures.
2. Static input-model validation.
3. Resource and operation authorization.
4. Contextual business constraints and conflicts.
5. Dependency and execution failures.
6. Outcome reconciliation after ambiguous interruption.

These are semantic stages, not a mandated validation ordering. Authenticate before exposing scoped information; avoid an error revealing hidden resource existence. Use the supported MCP version's protocol-error and tool-execution-error forms (see [protocol references](#protocol-references)). Preserve appropriate auth challenges. Do not convert all application exceptions into permission denial.

A safe diagnostic projection:

    stable code + operation identity
    safe field path / rule + allowed constraint
    short correction-oriented explanation
    outcome: not_committed | committed | unknown (only if evidenced)
    recovery: correct_input | refresh_authority | reload_revision |
              reconcile_original | wait_within_budget | stop
    unchanged-retry policy and retry interval where appropriate
    opaque correlation reference + official documentation URL

These are example application fields, not MCP-defined top-level fields. Use a compatible result content/metadata or documented application error schema. Ensure plain-text errors carry the essential code, field, correction, outcome and reference even when structured data is stripped. A retryable boolean without a recovery category is ambiguous: distinguish retry unchanged, correct and resubmit, and reconcile original request.

| Situation | Safe diagnostic | Agent action |
|---|---|---|
| Required field absent | Field path, required rule | Supply from legitimate source |
| Invalid operation key | Field path, actual pattern/format | Generate a valid key for the rejected logical attempt only when non-commit is established |
| Contextual value stale | Authorized current discovery route; no hidden value leakage | Re-read permitted values |
| Missing scope | Legitimate auth/approval route | Stop or reauthorize |
| Hidden/missing resource | Indistinguishable response where needed | Discover authorized targets, never probe IDs |
| Revision stale | Expected-version conflict; current version only if permitted | Read, reconcile and obtain renewed approval if applicable |
| Duplicate key, different payload | Stable idempotency conflict | Reconcile original, do not invent a new key to bypass |
| Dependency timeout | Correlation and known/unknown effect | Read back or replay under documented idempotency |
| Rate limited | Budget and retry guidance when available | Back off, bound retries, report blocker |
| Unrecognized tool | Refresh supported discovery and documentation | Never invent a substitute |

Redact submitted values in validation diagnostics, especially nested errors and exceptions from third-party APIs. Provide safe correlation even when the main mutation transaction rolls back. Diagnostics are evidence, not a channel for unrestricted payload access.

## 7. Mutation reliability and authorization

Define the identity of one logical request (principal, scope, operation, caller's key and relevant target) and canonical payload comparison. Do not confuse JSON-RPC message IDs, trace IDs, record IDs and durable operation identities. A new RPC attempt may use a new transport correlation ID while preserving the original logical identity. A same-key, same-payload replay must follow the documented receipt behavior; a changed payload must fail clearly. Document retention/expiry and compatibility across versions; a missing receipt after expiry is not proof of non-execution.

Commit canonical effects and durable receipts atomically where possible. For external effects, design an explicit pending/unknown/reconciled state and authoritative inspection or compensating action. Do not claim local rollback undoes a remote side effect. Exercise concurrency, process restart, lost response after success, duplicate submissions, policy changes and version conflicts.

Resolve caller identity from authenticated transport, never from a user-provided actor field. Apply tenant/resource/revision policy on every operation and recheck at the commit boundary where state can change. Scope cursors, handles, jobs, document links and retry receipts to appropriate authority. Public docs, cached tool lists, model judgment and tool hints cannot expand grants.

## 8. Transport, schema and compatibility discipline

Verify a returning connection across the change and an independent first connection through the same deployed entry point. Test a scoped operation and a denial on both. Record the actual client surface and version. A shared protocol or OAuth label alone cannot establish application compatibility.

For OAuth, declare supported registration paths, client authentication methods and redirect rules. Use one validation policy per supported capability. Verify the registered redirect, client, intended resource and granted scope at the relevant steps. For public authorization-code clients, require S256 PKCE and check missing or incorrect proofs. Exercise denial, expiry, renewal and withdrawal under the deployed permissions. Keep the consent destination visible and reject mismatches without sending credentials to an untrusted address.

Pin the supported protocol/SDK combinations. Implement the correct lifecycle, request metadata and result forms for each, not a hybrid. Test real HTTP ingress or stdio transport, auth, size limits, timeouts, cancellation, rate limits and proxy behavior. Avoid leaking credentials or sensitive parameters through headers, URLs, logs or tracing. For modern protocol header mirroring, use only permitted, non-sensitive fields and test header/body agreement; never mirror secrets or PII.

Check both ends of schema translation. Hosts may flatten references, ignore annotations, omit defaults, narrow JSON Schema dialects or only expose text. Test the actual model-facing representation and the real handler, including old clients. If a safe representation cannot be produced, reject clearly or expose a compatible operation; do not silently widen validation.

Roll out a contract change in order: assess compatibility; update the authoritative operation; regenerate all projections; test old/new clients and replay; deploy compatible artifacts; verify actual runtime and docs; observe adoption; retire aliases only under an explicit migration policy. A schema digest identifies a version, not a guarantee of backwards compatibility.

## 9. Implementation sequence and audit

1. Inventory existing operations, handlers, models, docs, scopes and consumers. Capture source/runtime version; label unknowns.
2. Select a thin vertical slice with a real failure mode and a legitimate read, write and verification journey. Freeze positive, negative and security fixtures.
3. Establish one operation owner and executable models; preserve policy and existing compatibility.
4. Generate tool definitions, official reference and example projections. Add field descriptions and discovery prerequisites.
5. Normalize errors and reliable receipt/recovery behavior using the shared core.
6. Test differential schema/runtime parity, adapter parity under equivalent authority, authorization and side effects.
7. Exercise real deployed client discovery and self-service repair. Expand operation by operation; require every advertised operation to meet its applicable gate.
8. Record the exact deployed build, contract version, docs version, client/SDK matrix, test outcomes and remaining gaps. No claim of release based on a generated page or passing mock alone.

Use the [audit template](../starter/templates/mcp-adoption-audit.md) to inventory each operation and record evidence. See [MCP discovery engineering](MCP-DISCOVERY-ENGINEERING.md) for the client-side algorithm and tests.

## Protocol references

The operation registry, doc paths, evidence model and audit gates above are ShoStack recommendations; conform to the protocol version you actually support. Official reference material checked on 9 December 2026:

- [2025-11-25 tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
- [2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)
- [2026-07-28 tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [2026-07-28 discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover)
- [2026-07-28 caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)

No particular framework, implementation language, product architecture or upgrade deadline is prescribed.
