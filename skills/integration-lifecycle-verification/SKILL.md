---
name: integration-lifecycle-verification
category: operating
maturity: candidate
---

# Integration interoperability and lifecycle verification

## Intent

Find out who can start using an integration, who can keep using it after a change, and what happens when their authority ends. A returning user can skip the exact step that blocks a new user.

## Use when

An integration gains a client, changes an authorization or discovery rule, upgrades a server or claims to work across applications. Also use this when one client works and another fails.

## Core rule

Prove first use and continued use independently. Make each claim as specific as the client, build, account permissions and steps actually exercised.

## Procedure

1. **Define success in the user's terms.** Pick one meaningful operation, its expected result and a nearby operation the actor must be denied. Record the build, entry point, effective permissions and rollback trigger. Use disposable data for changes.
2. **Keep a returning connection.** Establish it on the previous build. Preserve its registration, grants and cached state across the upgrade. Repeat the operation through the usual entry point. Record which setup steps it skipped.
3. **Start fresh separately.** Use an isolated profile and check server-side state too. Start without a prior grant or cached client registration where registration is dynamic. For preconfigured clients, keep the required configuration. Follow discovery, setup, consent, credential exchange and the first authorized operation. Mark the first failing step and leave later steps untested.
4. **Change one variable.** Compare equivalent clients or builds under equivalent permissions. Try an independent implementation when claiming interoperability. Distinguish a hosted application, a command-line client, a library and a simulated callback. Reproduce a suspected regression on the earlier build before assigning a cause.
5. **Exercise the rest of the lifecycle.** Test expiry, renewal, reconnect and withdrawal. Check the allowed and denied operations again after each transition. Race competing requests at shared limits and at single-use steps. Check durable state and ensure a reconnect cannot repeat an earlier write.
6. **Verify the delivered build.** Match the artifact to the tested revision and repeat safe checks through the installed entry point with ordinary permissions. Record gaps, the recovery path and the narrowest supported claim. Keep test and installed results separate.

## Non-negotiables

- Describe supported capabilities and validate them consistently across clients. A client name cannot grant extra authority.
- For OAuth, test the declared registration and authentication methods, the registered return address, the intended resource and the granted scopes. Exercise proof of possession where required. Reject mismatches before granting access.
- Keep secrets, callback query strings and personal data out of evidence. Use safe stage names, outcomes and opaque run references.
- A successful login proves only the steps completed. Check what the user can actually see or do.

## Verification

Keep one row per client, environment and starting state. Record expected and observed results, evidence, skipped stages and remaining uncertainty. For MCP, use the [adoption audit](../../starter/templates/mcp-adoption-audit.md), sections 4 and 5.

**Fictional example.** A returning booking assistant can list available projectors after an upgrade. A new assistant fails registration before the user sees a consent screen. A library test completes renewal. Report continued access for the first assistant, blocked onboarding for the second and renewal in the library. Hold the onboarding claim until a clean connection can complete the same lookup and a restricted lookup stays denied.

## Anti-patterns

- Clearing browser cookies while silently reusing a server-side grant.
- Counting a callback intercepted by a test as a completed hosted sign-in.
- Relaxing return-address checks to make one client pass.
- Treating a missing trace as proof that a recent change caused the failure.

## Evidence basis

**Observed.** On one service an existing connection worked while a clean registration failed. An isolated comparison reproduced a policy mismatch. Subsequent checks covered different parts of the lifecycle in different clients.

**Inference.** Separate starting states and stage-level results expose gaps that a single green connection check hides. Multiple clients on one service still count as one implementation. Maturity remains **candidate**.
