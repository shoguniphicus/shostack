# 2026-12-18 — Credential exposure and database incident diagnosis

## Scope
Package a reusable, read-only-first diagnostic procedure for suspected secret disclosure, unexpected database connections and the resulting blast radius. Initial implementation reference: MySQL-family databases on host, container or managed infrastructure. No production changes or client data are in scope.

## Evidence and interpretation
- An operator-reported incident class motivates the procedure; no primary incident artifacts have been reviewed for this change. Treat it as a provisional candidate, not proven operational proficiency.
- Read the repository instructions, disclosure/evidence policies, environment-fidelity and privacy-aware observability skills, and skill indexes.
- Reviewed official MySQL 8.4 references on account host matching, connection statistics, host cache, process list and server logs, and Docker packet filtering documentation. Reference behavior is not production evidence.
- Important distinction: exposure, reachable service, authenticated connection, statement execution and data transfer are different claims. Missing or expired logs cannot disprove an incident.
- Main was current at the base of dev. Dev already contains an unrelated open review; isolate this change from main rather than alter that workstream. Reconcile dev after independent review.

## Planned deliverables
- Skill contract plus practical, version-aware command reference.
- Synthetic acceptance scenarios with expected evidence classifications and a private incident report template.
- Public indexes linking the new candidate.

## Verification pending
Review for disclosure safety, read-only defaults, bounded queries, explicit blocked/unknown states and index links. Production validation and independent scenario execution are not claimed.

## Implementation and verification
- Added the skill, a MySQL-family diagnostic command reference, a private incident report template with 18 synthetic acceptance scenarios, and both index links.
- Re-fetched all six changed files from the feature branch. Static checks passed: all eight required skill sections present; candidate maturity; 13 SQL statements in fenced SQL blocks begin with SELECT or SHOW; 18 unique scenario IDs; both index links present; all seven distinct local reference targets resolved; required evidence status vocabulary present.
- Reviewed command scope and disclosure boundaries: no raw secret retrieval, full environment/process SQL dump, credential guessing, log resets, service mutation or cross-tenant tests in the diagnostic command blocks. Generic product references and synthetic examples only.
- Compared feature branch against main: two commits ahead, zero behind at review time, six expected changed files only. Existing unrelated dev review was not modified.
- Limitations: static structural checks do not establish SQL compatibility on every version or an agent's incident classification accuracy. No client database/host, real logs, live connectivity probes, destructive recovery, or synthetic deployment acceptance run was available. Treat all runtime checks as unexecuted until an authorized environment is supplied.
- Next: independent review, controlled acceptance exercise, then promote only on real evidence. Keep public artifacts disclosure-safe and actual incident reports private.

## Operator clarification — DayBreak and personal operating toolkit

The operator identifies this procedure as part of the broader DayBreak security capability and wants to communicate that ShoStack skills are directly usable by him as well as by coding agents. Added a tool-agnostic, optional DayBreak source-review integration boundary to the skill. DayBreak findings inform source diagnosis; the operator/agent still requires separate authorized runtime access and evidence for live incident response. 9order portfolio PR #48 links to this review and explains the distinction. No executable integration, production access or additional live qualification is claimed. This is a documentation clarification only.
