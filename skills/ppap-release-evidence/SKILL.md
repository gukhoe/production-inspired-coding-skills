---
name: ppap-release-evidence
description: Use when a release candidate already exists and a reviewer needs evidence tying that exact artifact to checks, installation and recovery.
metadata:
  version: "2.1"
---
# Ppap Release Evidence

1. Link requirements to executed checks, source identity, build/configuration inputs, commands, exit status and artifact hashes.
2. Separate candidate verification, installed-file matching and live workflow acceptance. A successful build or document bundle is not operational readiness.
3. Record unresolved risks, migration/repair/rollback evidence and existing release authority. Complete with a reviewable package; unavailable mandatory proof remains UNVERIFIED.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

A wheel passes repository tests. Hash the candidate, install that wheel in a clean environment and invoke its published entry point. Link the exact artifact and output to the release record.
