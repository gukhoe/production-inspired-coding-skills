---
name: apqp-stage-gates
description: Use when planning or reviewing a multi-stage delivery where one team or component must accept another stage’s output before work advances.
metadata:
  version: "2.1"
---
# Apqp Stage Gates

1. Select only risk-appropriate gates; trivial changes need no formal ceremony. Identify producer, receiver, inputs, outputs and acceptance at each chosen handoff.
2. Check current evidence separately from reviewer identity and acceptance. A missing reviewer is a review gap, not a corrupt artifact.
3. Prevent promotion when mandatory evidence or a high-impact mode remains unresolved. Complete when each applicable receiving owner has reviewed exceptions; evidence readiness does not itself authorize deployment.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

For a staged import replacement, name the owner receiving the parsed records and the acceptance check at that handoff. Record an unresolved encoding exception at the design gate before scheduling data migration.
