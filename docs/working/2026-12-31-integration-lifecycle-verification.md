# Proving new and returning connections independently

31 December 2026

## Scope and baseline

Extend the MCP server standard, discovery guide, adoption audit and release evidence with a reusable operating skill. The default branch is at bf3380c. The shared development branch carries a separate open draft for knowledge continuity. Keep this proposal reviewable on its own from the default branch. Preserve the existing discovery and schema checks.

## Evidence and interpretation

An existing authorized client could read its expected resources while a fresh client failed during setup. That read had skipped registration. An isolated comparison reproduced a callback policy mismatch using otherwise equivalent public clients. The observed restriction predated a suspect rebuild. The original request was unavailable, so the experiment identifies a sufficient failure condition without attributing every historical error to it.

After the change, a real command-line client connected. A second client's OAuth library completed renewal, and a separate protocol client read the expected subset of resources. Browser simulations exercised hosted return addresses with intercepted callbacks. The installed service preserved the existing connection. These results have different scopes. They leave fresh sign-in through the hosted applications unverified.

One service with multiple clients supplies one implementation. Keep the new skill at candidate maturity. Publish only the method and a fictional equipment-booking example.

## Acceptance

Cover independent fresh and returning sessions, scope, denial, renewal, revocation, contention, recovery, redaction and the installed build. Demonstrate a partial result that prevents a broader compatibility claim. Verify links, skill structure, audit identifiers and existing fixtures. Preserve the earlier distinction between validation, discovery and host exposure.

## Changes and verification

Added the candidate skill, cross-references in the operating guidance, connection checks in the server and discovery standards, and a release evidence prompt. The adoption audit now records each client's starting state and adds cases L01 through L09. A returning lookup can pass while the fresh row stops at registration. The example leaves later stages untested.

- A local Markdown check found one extra result cell in each blank matrix row. Corrected the rows and reran the check. All 14 changed files passed table width and local link checks (103 references, including fragments). The candidate metadata and eight required sections passed. All 56 numbered audit cases have unique IDs.
- Ran `python starter/mcp/check-fixtures.py` with an isolated dependency path. All 19 static schema fixtures passed. They exercise the existing example contract only.
- Checked the staged diff for whitespace and private identifiers. The new cases are instructions for adopting projects. No client runtime, deployment or second independent adoption was tested by this documentation change.
