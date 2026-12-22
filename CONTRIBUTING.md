# Contributing to Career Agent Skills

**Project → Issue → Branch → PR → Test → Review → Close**

Use English and fictional examples throughout. Keep private information out of public discussions, attachments, test evidence and commit metadata. Agents also follow [AGENTS.md](AGENTS.md).

## From proposal to merge

1. **Project.** Identify the relevant GitHub Project. If you lack board access, ask a maintainer to attach the issue and update its status.
2. **Issue.** Search for existing work. Use the feature, bug or evaluation form for new work. State scope, exclusions and observable acceptance criteria. Add the issue to the project before implementation.
3. **Branch.** Start from current `master`. Use `<type>/<issue>-<short-description>`, for example `docs/4-working-agreement`. Keep unrelated changes separate. Never push directly to `master`.
4. **PR.** Open a pull request against `master` and add it to the project. Include `Closes #<number>` for an issue fully addressed by this PR. Use `Refs #<number>` for partial work.
5. **Test.** Run the checks below on the PR head. Post the commit SHA, commands, outcomes, failures and limitations. Retest after changes.
6. **Review.** Ask the maintainer to check the diff, evidence and acceptance criteria. Resolve feedback before merging. Only merge the reviewed revision with explicit maintainer approval.
7. **Close.** Confirm the merge into `master` and verify the acceptance criteria. Check that the linked issue closed and the board shows Done. If automatic closure failed, close it manually with the merge link. Keep partial work open.

## Board status

| Stage | Entry condition |
| --- | --- |
| Backlog | An issue describes the need. |
| Ready | Scope and acceptance criteria are clear. |
| In Progress | Work has started on the issue branch. |
| In Review | The PR has test evidence and awaits a decision. |
| Done | The approved change has merged and the issue is closed. |

On three-column boards, use Todo for Backlog and Ready, In Progress for implementation and review, and Done for completed work. Use the issue and PR to show the finer stage.

## Choosing checks

- **Documentation and forms.** Run `git diff --check origin/master...HEAD`, follow local links, parse the YAML and check required fields, unique IDs and PR checklist wording.
- **Skills and evaluation changes.** Follow the [evaluation protocol](evals/PROTOCOL.md). Freeze fictional inputs and criteria before execution. Use fresh contexts, preserve failed outputs and report regressions. Separate forced use, catalog selection and automatic activation. Record time or cost only when measured.
- **Archived evaluation 01.** Run `python3 evals/runs/01/verify.py` and `python3 evals/runs/01/test_verify.py` from the repository root to check the archived data and its verifier. New behavior requires a fresh evaluation.

Do not edit an archived score to resolve a disputed criterion. Explain the disagreement and propose a new version in a separate issue.
