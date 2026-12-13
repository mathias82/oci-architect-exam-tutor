# OCI Architect Associate Exam Tutor — 1Z0-1072-26

An independent, documentation-based AI study skill for the **Oracle Cloud Infrastructure Architect Associate 2026** certification (**1Z0-1072-26**).

Learn the architectural reasoning behind OCI decisions, rather than memorize exam answer letters.

## Exam editions

Current edition: **2026.1** (1Z0-1072-26). Future exam versions will be tracked in releases while this repository keeps its stable name.

## What's included

- 50 original scenario-based practice questions with English explanations.
- 50 active-recall flashcards.
- Focused theory, exam traps and comparison tables for IAM, networking, compute, storage, and security.
- Adaptive one-question-at-a-time coaching, exact-match multi-select grading, spaced repetition, and unseen-mock readiness tracking.
- Direct links to official OCI documentation.

## Getting started

Clone the repository, then use it as an agent skill in a tool that supports SKILL.md and relative references.

```sh
git clone https://github.com/mathias82/oci-architect-exam-tutor.git
```

Import the repository folder as a skill if your agent supports it, or provide the SKILL.md and references folder to your AI assistant. Installation steps vary by client.

Example prompt:

> Use the OCI Architect Exam Tutor skill. Ask 50 difficult questions one at a time, grade strictly, explain every option in English, and prioritize my mistakes.

## Files

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Agent tutor instructions |
| [Theory](references/theory.md) | Comparison tables and important distinctions |
| [Flashcards](references/flashcards.md) | 50 active-recall cards |
| [Scenarios](references/scenarios.md) | 50 original practice questions |
| [Sources](references/sources.md) | Documentation and learning references |

## Scope and accuracy

This project is not affiliated with, endorsed by, or certified by Oracle. It does not contain official MyLearn practice questions or real examination questions. The questions are independently authored study scenarios, not exam dumps. No claim is made that the material matches the actual exam difficulty or guarantees a pass. Verify current exam objectives and service behavior in [Oracle MyLearn](https://learn.oracle.com/ols/learning-path/become-an-oci-architect-associate/163512/162234) and [OCI documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm).

Inspired by the source-routing approach in [Oracle Skills](https://github.com/oracle/skills) and the study organization of [Certification Study Library](https://github.com/cterpening/certification-study-library). Third-party documentation remains subject to its own terms. Contributions that improve factual accuracy, scenario quality, or source coverage are welcome. Please include documentation links and avoid protected exam content.

## License

MIT for original repository material; third-party marks and documentation are not relicensed.
