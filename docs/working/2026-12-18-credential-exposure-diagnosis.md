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
