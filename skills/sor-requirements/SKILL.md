---
name: sor-requirements
description: Use before coding a feature when two reasonable interpretations would produce different results. Resolve units, date boundaries, round-off policy and acceptance examples with the requester.
metadata:
  version: "2.1"
---
# Sor Requirements

1. Specify input/output examples, units, precision, ranges, invariants and exclusions. Map each consequential requirement to an observable check.
2. Resolve consequential policy or irreversible choices with the user. Document reasonable reversible assumptions and continue independent work.
3. Track added scope separately. Complete when implementation and test expectations agree, without inventing a GUI, database or other unrequested feature.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

A report should show the daily total. Ask which time zone defines a day if the answer changes the total. Write two timestamped inputs on opposite sides of that midnight and their expected groups.
