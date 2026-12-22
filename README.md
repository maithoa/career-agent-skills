# Career Agent Skills

Reusable, evidence-driven Agent Skills for a candidate's own career search and application preparation. Built from iterative workflow development; no personal candidate records, real applications, credentials or application trackers are included.

## Skills

- [Job Search](skills/job-search/SKILL.md) — discover, verify, deduplicate and rank opportunities while preserving uncertainty.
- [Job Application Preparation](skills/job-application-preparation/SKILL.md) — produce review-ready, evidence-backed application materials and identify missing decisions.

Both skills are read-only with respect to employers. Neither submits applications or contacts recruiters. Candidate records should stay in a private environment.

## Evaluation

Each skill has three fictional quality test cases and positive/negative trigger probes. Inputs use reserved example-domain identifiers or fictional employers. Run the same prompt and frozen inputs with and without the skill in isolated sessions. Evaluate outputs against pre-specified criteria, include failures and review effort, and report variability. A single smoke run is not proof of improvement. See [evaluation protocol](evals/PROTOCOL.md), [job-search fixtures](evals/job-search/evals.json) and [application-preparation fixtures](evals/job-application-preparation/evals.json).

## Roadmap

1. Draft skills and frozen fixtures.
2. Run paired benchmarks and improve weak cases; test skill activation separately.
3. Validate with consented, private real-world usage; never publish private data.
4. Expand into engineering leadership coaching only after its practice and feedback loop is validated.

License: pending explicit selection before a licensed release.

## Contributing

Read the [contribution workflow](CONTRIBUTING.md) and [agent working agreement](AGENTS.md) before starting a change.
