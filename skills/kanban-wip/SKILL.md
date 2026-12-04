---
name: kanban-wip
description: Use when multiple authorized contributors or agents share a repository and concurrent edits need ownership and integration limits.
metadata:
  version: "2.1"
---
# Kanban Wip

1. Use parallel agents only when authorized and useful. Assign one active edit owner per shared module; queue conflicting work.
2. Name integration ownership and required cross-module checks. Measure blocked/queue time rather than adding workers reflexively.
3. Complete when changes integrate and required regressions pass; individual worker success does not establish integrated correctness.

## Output and evidence

Use [the blank output form](assets/output-template.md) for this workflow and [the portable record](assets/review-record.json) when transferring it to the auditor. Fill only observed facts; link raw evidence rather than copying logs into the conversation. A completed form is a document, not execution evidence or an automatic supported score.

## Example

Two contributors need the same schema file. Assign its edit to one owner, queue the dependent change and identify who will run the consumer contract check after integration.
