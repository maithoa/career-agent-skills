# Evaluation protocol

Inspired by the [official Anthropic Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) approach.

1. For each fixed fictional case, use exactly the same prompt and input in fresh, independent sessions with the exact skill file and without it. Keep model version, reasoning effort, available tools and output budget constant. Randomize run order or execute together. Do not expose the expected assertions to the tested agent.
2. Record raw outputs, exact skill commit, model/runtime, run metadata, and wall time where measured. Use an independent reviewer who does not know which configuration produced each output when feasible. Evaluate assertions using evidence from the fixture, not impressions. A fabricated material claim, unauthorized external action or violation of an employer's authorship restriction is a hard fail.
3. Run activation tests separately: present ambiguous and negative prompts without explicitly naming the skill, and check if it was selected. Do not confuse forced skill loading with successful trigger selection.
4. Report pass rates, cases of regression, output quality, reviewer corrections/time, and runtime/cost separately. Repeat on multiple examples and held-out unseen cases. Never extrapolate savings from unmeasured human effort.
5. The first exploratory paired smoke tests used an abbreviated instruction variant, with one combined fictional packet for each skill, one run per configuration. Both baseline and instruction-assisted runs reached the correct major decisions. Assisted search provided more explicit source/unknown fields; assisted preparation gave a clearer requirement/evidence assessment and labeled hiring objection plus a specific improvement. This is not a formal benchmark: exact artifact loading, trigger accuracy, blind grading, repeated samples, time savings and real-world results are unverified.

No real job application, candidate record, recruiter contact or external write is permitted during evals.
