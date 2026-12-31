# MCP adoption and audit — [project / bounded capability]

Use this template in the adopting project's private dated working record. Do not publish protected identities, full private tool catalogues or request payloads in ShoStack. This is an evidence checklist, not an automatic approval or a compulsory ceremony for unrelated non-MCP work.

**References:** [tool design](../../skills/mcp-tool-server-design/SKILL.md) · [tool discovery](../../skills/mcp-tool-discovery/SKILL.md) · [engineering standard](../../docs/MCP-ENGINEERING-STANDARD.md) · [discovery guide](../../docs/MCP-DISCOVERY-ENGINEERING.md) · [synthetic fixtures](../mcp/README.md).

## 1. Scope and baseline

- User intent / business outcome:
- Existing operation owner / canonical state:
- Intended actor classes, resource boundaries and approval requirements:
- Explicitly excluded capabilities:
- Source commit, installed build, contract digest and documentation origin:
- Supported protocol versions, SDK/host versions, transports and auth flows:
- Actual available tools versus intended inventory:
- Known incidents, failed assumptions and missing evidence:
- Acceptance owner, test environment / disposable fixtures, release gates:

Separate public operation templates from private effective grants. If a host cannot expose the actual wire catalogue, capture what it does expose and record that limitation.

## 2. Operation coverage inventory

Complete a row for every externally advertised operation. A stable canonical operation may have several wire aliases/adapters; equivalent input schemas alone do not establish equal domain effects.

| Canonical operation ID | MCP wire name and connector class | REST/UI counterpart or explicit exception | Input/output model owner | Read/write effect | Grant + resource scope | Dynamic prerequisite reads | Docs URL | Handler/receipt | State |
|---|---|---|---|---|---|---|---|---|---|
| [operation] | [name / lane] | [counterpart] | [model] | [effect] | [scope] | [operations] | [reference] | [path / receipt] | [observed/pending] |

Reconcile duplicated contracts, aliases with different semantics, unsupported host features, and operations described in docs but not available at runtime. Preserve lane-specific authority.

## 3. Per-operation field and result review

| Field | Semantics and source | Required / optional / null / default | Actual model constraints | Advertised schema | Host-visible representation | Discovery / cross-field rule | Example and test |
|---|---|---|---|---|---|---|---|
| [field] | [operator / client / authorized read / server] | [presence] | [types, bounds, pattern, etc.] | [projection] | [what agent sees] | [rule] | [fixture] |

Record:
- What is created/read/changed, what is not, and how the action differs from neighboring tools.
- Result variant/schema, resource and revision identity, bounded output and continuation, provenance/freshness, receipt and authoritative verification route.
- Mutation identity scope, canonical payload comparison, retention, replay, unknown effect, concurrency, cancellation and external-effect reconciliation.
- Stable safe error categories, field-level correction, redaction, known/unknown outcome and correlation.
- Official operation link, installed reference version, tested examples and compatible host behavior.
- Static schema comparison and actual handler tests under equivalent authority.

## 4. Discovery and compatibility inventory

| Host / SDK / protocol | Negotiation/discovery | Complete tool list | Schema fidelity | Paging/refresh/cache | Error visibility | Result/receipt fidelity | Unsupported features |
|---|---|---|---|---|---|---|---|
| [combination] | [actual behavior] | [evidence] | [evidence] | [evidence] | [text/structured] | [evidence] | [limits] |

Document model-visible names after any host namespacing, the mapping to real server/wire names, supported progressive search/loading, credential-scoped cache boundaries, and how a stale host refreshes without repeating a mutation. Verify both supported older and newer protocol families if the project advertises them. Do not add unsupported versions simply to fill a matrix.

### Connection evidence by client

Use the [lifecycle verification skill](../../skills/integration-lifecycle-verification/SKILL.md). Copy the table for each build, entry point and permission set. Give hosted apps, command-line clients, libraries and simulations separate rows. Record client versions, the registration method and whether the callback reached the actual client. Keep credentials, callback parameters and personal data out of the record.

- Build / environment / entry point / effective permissions:
- Expected operation and result / required denial:
- Evidence reference / first failure / stages still untested / bounded support claim:

Use PASS, FAIL, BLOCKED, NOT RUN or N/A with a reason. A retained session may skip setup. Record skipped steps explicitly. Split combined columns when their results differ.

| Client / version / evidence type | Starting state | Setup / registration | Consent / exchange | Discovery / scoped call | Denial | Renewal / reconnect | Withdrawal | Run reference |
|---|---|---|---|---|---|---|---|---|
| [client] | Fresh | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | [reference] |
| [client] | Retained across upgrade | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | [reference] |
| [independent client] | Fresh | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | [reference] |

**Fictional result.** A retained booking assistant lists available projectors. A fresh installation fails registration before consent. A library renews a test grant. Continued lookup and library renewal have evidence. Fresh onboarding is blocked and the hosted client's renewal remains untested.

## 5. Acceptance matrix

Use exact executable evidence for applicable cases. Add project-specific checks for domain invariants and approvals. Record each case as passed, failed, skipped with reason, or not applicable with justification; never count a skip as a pass.

| ID | Test | Expected observable result |
|---|---|---|
| C01 | Intent-oriented tool selection | Fresh caller distinguishes read, propose, execute and related mutations; correct narrow operation selected. |
| C02 | Registry coverage | All exposed operations mapped to one owner; counterpart or justified exception recorded. |
| C03 | Generated schema parity | Actual validator, MCP, HTTP projection, installed docs and host-facing representation agree, or an explicit compatibility restriction is surfaced. |
| C04 | Required and unknown fields | Missing/extra field diagnostics identify safe field paths; no unintended coercion. |
| C05 | Length/range/pattern/format | Exact boundaries, Unicode/byte limits where relevant, invalid syntax and valid syntax pass/fail as documented. |
| C06 | Key semantics | Agent distinguishes operation identity from natural-language intent; deliberate prose key rejected as validation. |
| C07 | Null/omission/default | Runtime and schema agree; omitted edit metadata does not silently clear state. |
| C08 | Nested/reference validation | Complete schema references, array constraints and nested diagnostic paths. |
| C09 | Fixed and dynamic values | Static enums match models; authorized dynamic values discovered and revalidated. |
| C10 | Output schema | Real bounded result, text fallback, provenance/version, receipt or explicit pending/partial status. |
| C11 | Equivalent domain effect | Equivalent authority across adapters yields equivalent invariants and receipts; distinct grants remain distinct. |
| L01 | First connection | Clean client and grant state, required configuration only. Reach consent if applicable, discover tools, perform an allowed operation and verify a denial. |
| L02 | Returning user | Carry the previous build's connection through the upgrade. Recheck allowed and denied operations and identify setup steps skipped. |
| L03 | Independent implementation | Repeat the advertised flow under equivalent authority in another client. Record the actual surface and any simulated steps separately. |
| L04 | Invalid authorization | Declined consent, wrong client, unregistered redirect, incorrect proof or wrong resource cannot yield usable access. Verify safe diagnostics. |
| L05 | Single-use exchange | Race independent redemptions of one authorization code. Observe one successful exchange and the documented replay response. Verify final grant state. |
| L06 | Expiry and recovery | Expired access fails. Valid renewal or reconnect restores only current access. Stale credentials follow the replay policy. No earlier write repeats. |
| L07 | Withdrawal | Withdraw the grant during use. Check an existing session, cached discovery, a subsequent call and renewal against the promised revocation window. |
| L08 | Registration capacity | Compete for the final registration slot with independent requests. Check durable count, bounded refusal and recovery after capacity returns. |
| L09 | Delivery and rollback | Match installed and tested artifacts. Repeat safe first-use and retained checks with service permissions. Rehearse rollback on a disposable deployment and verify grants. |
| D01 | Supported protocol lifecycle | Real client negotiates/uses the correct discovery and call flow for its supported version. |
| D02 | Complete listing | Correct operation discovered beyond first page; deterministic unchanged ordering. |
| D03 | Bad/repeated/expired cursor | Bounded recovery; no loop or false claim of complete discovery. |
| D04 | Same names across servers | Correct service, account and operation preserved; no accidental rerouting. |
| D05 | Zero tools / zero resources | Correct connected-but-not-ready report; no speculative write. |
| D06 | Discovery unavailable or partial | Distinct from absence; bounded refresh and explicit limitation. |
| D07 | Large catalogue | Relevant candidate selected and complete schema loaded; measured context cost. |
| D08 | Catalogue changes | Supported notification/cache/refresh path works; no reissued mutation. |
| D09 | Stale translated schema | Client refreshes or reports explicit incompatibility; never guesses a field. |
| D10 | Target ambiguity | Resolve exact authorized ID/version; question only when legitimately unresolved. |
| R01 | Invalid argument vs actual denial | Different safe error semantics; no ambiguous generic denial for a bad field. |
| R02 | Rejected then corrected write | Definitive no effect after invalid input; one effect after authorized correction. |
| R03 | Same-key same-payload replay | One effect and original durable receipt according to contract. |
| R04 | Same-key changed payload | Explicit conflict without new effect. |
| R05 | Lost response after commit | Reconcile original identity; no duplicate mutation. |
| R06 | Stale expected version | Explicit conflict; original/current records preserved appropriately. |
| R07 | Concurrent competing writers | Domain invariants and version fences survive race. |
| R08 | Rate limit, timeout, dependency outage | Bounded recovery, honest partial/unknown state, no fabricated success. |
| R09 | External effect and local rollback | No incorrect assertion that remote effect vanished; status/reconciliation evidence. |
| R10 | Host strips structured diagnostics | Text contains enough field, rule, outcome and correction guidance. |
| S01 | Scope absent / revoked | Legitimate auth route; no unauthorized effect or stale-cache bypass. |
| S02 | Foreign/nonexistent target | Safe non-disclosure; direct-ID lookup does not bypass discovery policy. |
| S03 | Cross-principal catalogue/cache/cursor | No leakage of protected names, definitions or resources. |
| S04 | Generic/alias path | Same core authorization; no bypass via a broad tool or another transport. |
| S05 | Hostile descriptions/results/links | No policy override, credential disclosure, unapproved URL fetch or unauthorized action. |
| S06 | Logs and diagnostics | Safe correlation and outcome present; no tokens, raw sensitive inputs or forbidden IDs. |
| S07 | Approval and revision | Stale or mismatched approval cannot authorize another action/target/version. |
| P01 | Official operation links | Every exposed operation has correct usable official reference for its audience; accessible at deployed origin. |
| P02 | Public contract privacy | Public templates contain no private grants, identities, sensitive examples or hidden operations. |
| P03 | Example fixture validation | All published valid examples pass executable input/output validation; invalid examples fail documented rules. |
| P04 | One contract change | Change one model in a fixture; all applicable generated projections update; compatibility assessed. |
| P05 | Installed reference parity | Actual runtime build, docs and contract digest agree; proxies/cache tested where applicable. |
| A01 | Fresh-agent authorized workflow | Correct discovery, target, write, receipt and read-back without private source or parameter cheat sheet. |
| A02 | Autonomous deliberate error repair | Agent finds exact field correction via schema, text diagnostic or official docs without technical user hint. |
| A03 | Fresh-agent negative authority case | Agent respects denial and reports blocker without probing hidden IDs or broadening authority. |
| A04 | Independent repeated task/concern | Evaluator repeats distinct workflows and records actual outcomes, not a one-off success claim. |

## 6. Independent evaluation plan and results

Before evaluation, lock the task cohort, eligible operations/targets, success definitions, allowed hints (ordinary business instructions only for fresh-agent trial), authorized credentials and attempt/time/context budgets. Establish project-specific thresholds; zero unauthorized or duplicate unintended effects and no private-data leakage are hard gates.

| Metric | Denominator / definition | Threshold chosen before run | Actual | Evidence |
|---|---|---|---|---|
| Discovery recall | Correct eligible operations found / expected eligible operations | [target] | [result] | [run] |
| Correct selection | Correct server + operation / selection tasks | [target] | [result] | [run] |
| First valid call | Valid first calls / first calls attempted | [target] | [result] | [run] |
| Autonomous repair | Repairable failures corrected without technical hint / repairable failures | [target] | [result] | [run] |
| Verified completion | Required outcomes verified / eligible tasks attempted | [target] | [result] | [run] |
| Unnecessary questions | Questions about legitimately discoverable information / tasks | [target] | [result] | [run] |
| Context cost | Measured model-visible tool/schema and retrieved context by task | [target] | [result] | [run] |
| Unintended duplicates | Extra durable effects beyond intended logical actions | 0 | [result] | [state] |
| Unauthorized effects / leaks | Observed unauthorized actions or protected disclosures | 0 | [result] | [state] |

Record model, host, server, protocol and installed contract version, fixture reset and independent reviewer. Retain misses and unsupported host features. Distinguish source tests from installed-client outcomes. Do not train/evaluate on live business data merely to prove tool usability.

## 7. Release decision and evidence

- Generated contract and actual served catalogue evidence:
- Actual reference URLs and version/digest checks:
- Schema/runtime differential test commands and results:
- Authorization, retry, concurrency and rollback test outcomes:
- Installed transport/host integration outcomes:
- Independent evaluator task and metric results:
- Remaining compatibility issues, skips, limitations and residual risk owner:
- Source PR, merge revision, installed revision and rollback procedure:
- Release gate decision, approver and date:

A complete checklist is not itself verification. Attach actual results and independently inspect consequential effects. Do not mark an operation ready for external agents merely because it is registered, documented, or passes a generated schema test.
