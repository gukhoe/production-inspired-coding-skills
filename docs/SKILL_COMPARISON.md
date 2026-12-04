# Selecting a production-inspired coding skill

We reviewed three public collections on December 4, 2026. GitHub displayed approximately 204k stars for Anthropic Skills, 333k for Superpowers and 35.4k for Vercel Agent Skills. These rounded repository-wide counts guided the sample. They do not measure individual skill usage or quality.

| Upstream skill inspected | Practice visible in the instructions | Change in the local collection |
|---|---|---|
| [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Uses realistic prompts, compares versions and revises descriptions based on observed results. | Added a repeatable description-selection check and retained prior wording where a rewrite introduced confusion. |
| [Superpowers Systematic Debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) | Traces an observation across component boundaries and tests one explanation at a time. | The 8D example follows one invoice across persistence and acknowledgement. The MSA example changes one checksum to see whether the test can identify that specific mismatch. |
| [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | Lists concrete situations for applying the skill and gives a compact index of which rule to consult. | The catalog now routes by the decision facing the developer. Each of the 16 standalone skills contains a short, original software scenario and a check the developer can perform. |

## When two skills fit the same incident

| Decision facing the developer | Start here | Evidence to bring back |
|---|---|---|
| Which checks does this edit invalidate? | control-plan | Affected callers, selected checks and reuse conditions |
| Would the test catch an incorrect result? | msa-test-reliability | A valid control and a single changed condition that fails for the expected reason |
| How could the proposed retry design damage data? | pfmea-risk | A failure mode, user effect and challenge at the write boundary |
| Where can we reject a known duplicate? | poka-yoke | Duplicate rejection and successful processing of a different valid request |
| Why did a defect recur and escape detection? | eight-d-root-cause | Reproduced occurrence cause and the specific check that missed it |
| What must stop while a critical gate is failing? | andon-jidoka | Affected operation and observable resumption condition |
| Which already-produced files or users are affected? | containment | Bounded population and remaining exposure |
| Who accepts the output of the next stage? | apqp-stage-gates | Producer, receiver and handoff acceptance |
| Which exact binary passed the release checks? | ppap-release-evidence | Artifact identity, installation check and recovery evidence |

## Reproduce the selection check

Run from the repository root with Python 3.11+. The first command requires the baseline commit in local Git history.

```sh
python benchmarks/skill-selection/check.py --ref fcb3a45
python benchmarks/skill-selection/check.py
python scripts/build_skills.py --check
```

The check ranks all 16 frontmatter descriptions for each English request using TF-IDF cosine similarity. A tie or no vocabulary match earns no credit. The baseline selected the intended skill in 13 of 16 cases. The initial rewrite scored 12. After reviewing the mismatches, the final descriptions scored 16. The three baseline misses involved identifying a prospective failure mode, preventing a stale write and checking whether a test could detect a defect.

These are development cases used during editing. They provide a reproducible regression check for this vocabulary. Generalization to unseen requests, actual model selection and downstream code quality remain unmeasured. See the [cases](../benchmarks/skill-selection/cases.json) and [scoring script](../benchmarks/skill-selection/check.py).
