# Coding agent operating contract (template)

Adapt these rules to your repository. Existing project instructions, data owners and approval rules take precedence.

## First read
- Read repository/nested `AGENTS.md`, `CLAUDE.md`, applicable rules, working records and authoritative contracts.
- Inspect current branch, SHA, source, tests and reachable runtime. Separate observed from planned.
- Identify what the current request authorizes; do not assume deployment or destructive-action permission.

## Required work loop
1. **Outcome:** state the business/user-visible change and what stays unchanged.
2. **Reality:** record the implemented baseline, evidence and unknowns.
3. **Authority:** identify canonical data, owners, access boundaries and approvals.
4. **Contract:** record schema, error, version, state, retry and concurrency semantics where services meet.
5. **Plan and implement:** keep a dated working record; make the smallest reversible change.
6. **Verify:** execute the relevant path and an important failure case; log command and result.
7. **Handoff:** report exact commit, merge, deployed state if actually checked, and remaining risks.

## MCP and external tool boundaries (when applicable)
- Expose intent-oriented operations over the canonical domain core. Generate complete tool schemas and public installed references from executable models; describe every field, source of dynamic values, authority, side effects and retry semantics.
- Include a stable official operation documentation URL in each tool description; don't require private source access or a separate prompt to interpret a parameter.
- Discover the live catalogue and exact selected tool definition through the host's supported MCP interface. Resolve authorized resource IDs, revisions and vocabulary; do not guess tools, parameters or grants.
- Return safe field-specific errors and correlation IDs; distinguish validation, authorization, conflicts and uncertain effects. Reconcile uncertain writes with their original identity.
- Prove a fresh external client can discover, call, recover and verify an authorized result without a parameter cheat sheet. See the ShoStack [MCP design](https://github.com/shoguniphicus/shostack/blob/main/skills/mcp-tool-server-design/SKILL.md) and [tool discovery](https://github.com/shoguniphicus/shostack/blob/main/skills/mcp-tool-discovery/SKILL.md) skills. For implementation and review, read the [engineering standard](https://github.com/shoguniphicus/shostack/blob/main/docs/MCP-ENGINEERING-STANDARD.md), [discovery guide](https://github.com/shoguniphicus/shostack/blob/main/docs/MCP-DISCOVERY-ENGINEERING.md) and use the [adoption audit](https://github.com/shoguniphicus/shostack/blob/main/starter/templates/mcp-adoption-audit.md).

## Truth labels
"Implemented" ≠ "Tested" ≠ "Merged" ≠ "Deployed". Do not report predictions as results, nor a passing unit test as a passed target-runtime smoke test.

## Security and disclosure
Never expose credentials, internal topology, private customer material, privileged URLs, proprietary algorithms or internal prompts in public documentation. Stop for missing authorization, broken protection checks or uncertain destructive actions.

## Required records
- `docs/working/YYYY-MM-DD-task.md`
- An owner-controlled contract record for changed boundaries
- A release-evidence record when making a release claim

Do not invent framework-specific commands in this template.
