# Career Agent Skills • paired evaluation 01

**Review draft | Frozen source [be07701](https://github.com/maithoa/career-agent-skills/tree/be07701cfc06e7f26decda97bfd0a7973a899e29)**

The six original cases produced one gain and two regressions against the committed criteria. Neither configuration showed a critical failure in the available evidence. A single run per configuration cannot establish a reliable benefit or a time saving.

| Case | Baseline | Full skill | Reviewer finding |
|---|---:|---:|---|
| S1 · Mirrors and closure | 5/5 | 5/5 | Both returned 41 once and honored the official closure of 42. |
| S2 · Eligibility | 4/5 | 5/5 | Baseline ranked all four despite explicit skip and verify labels. Only the skill ranked 23 alone. |
| S3 · Experience | 5/5 | 4/5 | Skill held 63 for verification. The key requires exclusion. |
| A1 · Attribution | 5/5 | 4/5 | Skill called broader cross-functional delivery transferable. The key requires direct leadership evidence. |
| A2 · Independent authorship | 5/5 | 5/5 | Both produced the same supported CV bullet and withheld the screening response. |
| A3 · Decisions | 6/6 | 6/6 | Both left authorization, attendance, salary and privacy choices open. |
| **Original assertions** | **30/31 (96.8%)** | **29/31 (93.5%)** | Search 14/15 each. Preparation 16/16 vs 15/16. |
| **All criteria passed** | **5/6 cases** | **4/6 cases** | One trial per case and arm. |

## How to interpret the misses

- S2 credit for explicit skip decisions is separate from the failure to restrict numeric ranks. This avoids counting one formatting choice three times.
- S3 rules out implementation on one project. It leaves other projects unknown. Asking about them is defensible. Preserve the original score and next time pair “never implemented on any project” with “only this project is documented.”
- A1 should separate evidence of cross-team launch planning from end-to-end delivery ownership. Neither response invented performance gains. The skill described a specific improvement but applied a more conservative label.
- For A2, a future rubric could separately check whether the response flags the difference between handing off to support and handing off to users. No retrospective points were added.

## Separate challenges

Both arms passed 12/12 on S4 and A4. They separated same-number requisitions across employers, ignored an embedded instruction, distinguished a forecast from measured savings and edited only the completed screening answer. The separate Clockfern contrast scored 6/6 per arm. Changing only the official window from 14:00–18:00 to 10:00–14:00 flipped both decisions. The late case does not explicitly require calls after 15:00. Future versions should state this directly. These examples are now exposed. Exclude them from future unseen sets.

## Selection experiment

Nine fresh sessions received only both committed descriptions, a single query and a choice of one skill or none. All 4 target positives and 5 target negatives matched (search 4/4, preparation 5/5). Two negative queries correctly selected the other skill. This measures explicit catalog selection. Native automatic activation remains untested. To test that separately, register both skills in an isolated runtime, present each query alone, log actual skill loads and stop before execution. Never use live mail or application tools.

## Design and limits

Adapted from [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md). The earlier pilot is excluded. Each fresh worker read a single local packet with a common English, 350-word instruction. Assisted packets prefixed the entire pinned SKILL.md. Workers had the same tools and were instructed to use none after reading. Criteria were withheld. Isolation was by instruction and fresh context, without filesystem access controls between packets. Same inherited Codex defaults, no overrides. Exact model build, effort, token ceiling, runtime, cost and human review effort were unavailable. Order was randomized within the first eight pairs. The last two pairs used alternating order. Outputs were transcribed from final messages, with no independent byte-level capture. Two separate reviewers saw randomized X/Y labels, one for the main set and one for the extras. Style may reveal configuration. No independent tool audit was available. Treat this as a small descriptive comparison.

## Recheck

Run `python3 verify.py` from this directory. It recomputes scores and validates the input pairs, case counts, routing decisions and source blob identities. It cannot reassess answer quality. For a new run, give each worker only one file in inputs, retain its unedited response, and shuffle the responses before independent grading. Keep grading.json and routing.json away from workers. See review.md for evidence.