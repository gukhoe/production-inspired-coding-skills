---
name: containment
description: Use when an existing defect may already affect other users, records or released artifacts and the affected population needs to be bounded.
metadata:
  version: "2.1"
---
# Containment

1. Identify affected versions, users and data. Preserve a last-known-good reference and isolate the development change.
2. Distinguish development isolation from operational containment. Use only authorized operational actions and record their actual outcome.
3. Complete when spread is demonstrably bounded or explicitly unknown, with recovery/resumption conditions and adjacent users checked.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

A released exporter drops the last row of some files. Identify affected versions and jobs, compare an affected file with an adjacent unaffected file and record which downstream recipients still need checking.
