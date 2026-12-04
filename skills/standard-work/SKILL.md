---
name: standard-work
description: Use for a routine coding change with a known expected output, such as adding an option while preserving the default. Follow the change from inspection through verification and maintainer handoff.
metadata:
  version: "2.1"
---
# Standard Work

1. Inspect the requested behavior, constraints and relevant source before editing. Select observable acceptance criteria proportional to the change.
2. Make the smallest coherent change. Run affected checks and required repository gates; an unavailable check remains UNVERIFIED.
3. Complete when the requested behavior and required checks are supported; summarize changed paths, executed evidence and residual risks.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

Add a delimiter option to an existing exporter. Inspect its callers, check the default comma output and one requested delimiter, then report the changed behavior and the two observations.
