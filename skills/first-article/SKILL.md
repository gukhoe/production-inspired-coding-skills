---
name: first-article
description: Use before applying a generator, migration template or configuration change across many similar targets.
metadata:
  version: "2.1"
---
# First Article

1. Build a representative instance and identify important variants and boundary conditions before scaling.
2. Verify both a good sample and a known-bad sentinel against meaningful oracles; one sample does not qualify every variant.
3. Record the qualified reference hash and variant coverage. Complete before propagation only when required variants pass; stop distribution of an unqualified template.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

Before regenerating 80 clients, build one client with an optional field and another with the field absent. Check wire output in both cases and introduce a wrong field name in a disposable copy to challenge the check.
