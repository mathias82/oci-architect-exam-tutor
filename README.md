# OCI Architect Associate Exam Tutor for Claude (1Z0-1072-26)

Prepare for the **Oracle Cloud Infrastructure (OCI) Architect Associate** exam with 180 original practice questions and drills, 50 flashcards and mock exams and adaptive practice. This independent, open-source Claude plugin explains every option in English and tracks the topics you miss.

**[Install in Claude](https://claude.ai/customize/plugins/id/c26c18d1-dd96-4d8a-af10-27798cbdf806%40anthropic-plugin-directory?via=directory)** · [Claude Code and other installation options](#installation) · [Choose a difficulty](#difficulty-selection)

[How I passed OCI Architect Associate using an AI tutor I built](docs/oci-architect-associate-study-guide.md) · Try a two-route networking exercise before installing.

## Choose your first OCI practice session

| Send this in chat | What you get |
|---|---|
| `quick start` | Five Medium questions |
| `diagnostic` | Ten questions across five domains |
| `daily challenge` | Three questions on demand |
| `progress` | Your score by topic and next reviews |
| `study plan` | A plan based on your time and missed concepts |
| `readiness` | Evidence from three eligible mock exams |
| `save progress` / `restore progress` | A summary you can carry into another chat |
| `professional practice` | Three separately scored architecture cases in preview, without full Professional exam coverage |
| `exit tutor` | Return to normal chat |

## Start or stop a session

After adding the plugin, select **Try in chat** and send this message.

> Use OCI Architect Associate Exam Tutor. Quick start.

You'll get five Medium questions across OCI topics, one at a time. Type **exit tutor** at any point to return to normal chat. The unanswered question won't affect your score. In chat, **exit** and **έξοδος** also work. In Claude Code, use **exit tutor** because the app reserves the slash command for leaving the CLI.

## Start your first OCI practice test

After installation, paste this prompt into Claude.

> Use OCI Architect Associate Exam Tutor. Give me 10 Exam-level questions on IAM, VCN routing, Compute and Block Volume. Ask one at a time. After each answer, explain why each option is right or wrong. Finish with my score and three topics to review.

For a focused review, try this follow-up in the same conversation.

> Give me five new Adaptive questions on the topics I missed. Change the scenarios and ask me to explain my reasoning before you grade each answer.

### Sample OCI networking question

A compute instance in a private subnet needs to read objects from OCI Object Storage in the same region. Traffic must stay on the Oracle network. Which gateway should the subnet's route table target?

- A. Internet gateway
- B. NAT gateway
- C. Service gateway

<details>
<summary>Show answer and explanation</summary>

**C. Service gateway.** Route traffic for the regional Object Storage service to the service gateway. An internet gateway requires a public IP on the instance for direct internet access. A NAT gateway provides outbound internet access. Neither is needed for this private service route. The instance still needs permission to read the objects.

</details>

## Exam editions

Current skill edition: **2026.4.0** (1Z0-1072-26). Future exam versions will be tracked in releases while this repository keeps its stable name.

## What's included

- 180 original scenario-based practice questions: 60 hard (including 10 integrated expert scenarios), 50 mixed, 40 advanced exam-oriented, 26 OCI volume-intensive, and 4 supplemental Linux storage drills, with English explanations and documentation links.
- English-only tutor output, including the setup menu, question count, weak topics and feedback, even when the learner writes in another language.
- Learner-selected difficulty: Easy, Medium, Exam, Hard or Adaptive. No forced difficulty; every level retains strict grading, full explanations and answer-position/length-bias checks.
- 50 active-recall flashcards.
- Focused theory, exam traps and comparison tables for IAM, networking, compute, storage, and security.
- Adaptive one-question-at-a-time coaching, exact-match multi-select grading, spaced repetition, and unseen-mock readiness tracking.
- Direct links to official OCI documentation.

## Installation

### Claude Directory (recommended for Claude users)

Open the [OCI Architect Associate Exam Tutor listing](https://claude.ai/customize/plugins/id/c26c18d1-dd96-4d8a-af10-27798cbdf806%40anthropic-plugin-directory?via=directory) and install the plugin directly from the Claude Directory. This edition is self-contained and uses bundled study material with descriptive source citations. No manual ZIP upload or repository clone is required for the Directory installation.

### Quick install (Agent Skills CLI)

Install the public skill directly from GitHub using the [Skills CLI](https://skills.sh/docs/cli) with your chosen agent when prompted:

```sh
npx skills add https://github.com/mathias82/oci-architect-exam-tutor --skill oci-architect-exam-tutor
```

For the GitHub CLI (version 2.90.0+ with `gh skill` support):

```sh
gh skill install mathias82/oci-architect-exam-tutor oci-architect-exam-tutor --scope user
```

### Claude Code marketplace

In Claude Code, add this independent community marketplace, then install the plugin:

```text
/plugin marketplace add mathias82/oci-architect-exam-tutor
/plugin install oci-architect-exam-tutor@mathias82-oci-study
```

The plugin exposes the namespaced skill `/oci-architect-exam-tutor:oci-architect-exam-tutor`. To avoid duplicate discovery, choose **one** installation method rather than installing both the plugin and a local skill copy. This is the separate repository-hosted marketplace installation method; use the Claude Directory link above for the published Directory edition.

For a clone-based installation, follow the options below.

The same self-contained Agent Skill works in GitHub Copilot and Claude Code. Both recognize the [shared project skill directory](.claude/skills/oci-architect-exam-tutor/SKILL.md); there is no need to install two project copies or configure an MCP server.

### 1. Clone the repository

```sh
git clone https://github.com/mathias82/oci-architect-exam-tutor.git
cd oci-architect-exam-tutor
```

### 2. GitHub Copilot

**VS Code:** Open the cloned folder in VS Code, open Copilot Chat in Agent mode, and ask it to use `oci-architect-exam-tutor`. Use a current Copilot/client version that supports Agent Skills.

**Copilot CLI:** From the repository directory, start `copilot`. In an existing session, run `/skills reload` and `/skills get oci-architect-exam-tutor` to check discovery. Invoke the skill with:

```text
/oci-architect-exam-tutor
```

### 3. Claude Code

Start Claude Code from the cloned directory:

```sh
claude
```

Then invoke the project skill:

```text
/oci-architect-exam-tutor
```

Approve workspace trust if requested. A current Claude Code installation and account are required.

### 4. Optional: install for all local projects

From the cloned repository, copy the complete skill folder (including `references/`) to the appropriate user-level directory. On macOS/Linux:

```sh
# GitHub Copilot (choose this for Copilot)
mkdir -p ~/.copilot/skills
cp -R .claude/skills/oci-architect-exam-tutor ~/.copilot/skills/

# Claude Code (choose this for Claude Code)
mkdir -p ~/.claude/skills
cp -R .claude/skills/oci-architect-exam-tutor ~/.claude/skills/
```

On Windows PowerShell:

```powershell
# GitHub Copilot
New-Item -ItemType Directory -Force "$HOME/.copilot/skills" | Out-Null
Copy-Item -Recurse -Force .claude/skills/oci-architect-exam-tutor "$HOME/.copilot/skills/"

# Claude Code
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse -Force .claude/skills/oci-architect-exam-tutor "$HOME/.claude/skills/"
```

Restart the relevant agent or reload skills where supported. To update a project clone, run `git pull --ff-only`; to update a personal copy, recopy the complete folder after pulling. Avoid installing multiple copies into locations scanned by the same agent, since they may shadow one another.

### 5. Claude.ai (web/desktop, manual alternative)

Prefer the published Claude Directory installation above. If custom Skills are enabled for your Claude account, package the full skill folder as a ZIP. From the repository root:

```sh
cd .claude/skills
zip -r ../../oci-architect-exam-tutor.zip oci-architect-exam-tutor
cd ../..
```

Alternatively, compress the `oci-architect-exam-tutor` folder using your operating system. The ZIP must contain the named skill folder, with `SKILL.md` and `references/` inside it.

In Claude, open **Customize > Skills**, choose **+ > Create skill > Upload a skill**, upload the ZIP, and enable it. Re-upload when you want a newer edition. This is separate from the local Claude Code installation.

### 6. Start studying

Use this prompt in either assistant:

> Use the OCI Architect Exam Tutor skill. Let me choose the difficulty. Ask 50 original questions, one at a time, grade strictly, explain every correct and incorrect option individually in English before advancing (one labeled rationale per displayed choice), track my mistakes, and prioritize my weak topics. Do not reveal the answers until I respond.

## Difficulty selection

Choose one before starting a new question session. Select a different level between questions without losing progress.

| Mode | Practice style |
|---|---|
| Easy | Core concepts and short, single-service scenarios |
| Medium | Realistic common architecture decisions with moderate constraints |
| Exam | Fixed mixed practice: about 20% Easy, 60% Medium and 20% Hard; a tutor-designed distribution, not actual exam calibration |
| Hard | Challenging scenarios and complex integrated cases |
| Adaptive | Starts Medium and adjusts after every 10 graded questions based on the learner's performance |

You may also select Weak Topics or Volume Intensive independently. Fixed timed Exam mocks remain separate from adaptive coaching for readiness tracking. Strict grading and English explanations for every answer choice apply to every difficulty.

Other examples:

- Start 20 Easy questions on IAM and Block Volume.
- Start a 50-question Medium session, one question at a time.
- Start a fixed Exam mode mock with 50 new questions.
- Use Adaptive mode for 50 questions and show my results by difficulty.

- Run an unseen 50-question hard mixed mock exam with integrated expert cases and grade it only after I finish.
- Compare OCI NAT Gateway, Service Gateway, Internet Gateway and DRG, then quiz me on realistic private-network scenarios.
- Drill me with flashcards based on my mistakes.
- Weak Topics: Block Volume, Boot Volume, Volume Groups, Backups, Cloning, Replication, Volume Performance, Volume Attachments, Linux Storage (`du`, `df`).
- Run Volume Intensive mode with 30 scenario-based questions, or use my weak volume topics for a 50-question mixed session.

Keep personal scores, mistakes, screenshots and official practice-test material in a private location; do not commit them to this public repository.

Official setup guides: [GitHub Copilot Agent Skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills), [Claude Code Skills](https://code.claude.com/docs/en/skills), [Claude custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

## Maintaining the shared package

The root `SKILL.md` and `references/` are the source of truth, retained for existing installations and generic Agent Skills clients. The `.claude/skills/oci-architect-exam-tutor/` package is a self-contained generated mirror for both Copilot and Claude. The `skills/oci-architect-exam-tutor/` mirror is for skills CLI, GitHub CLI and the repository-hosted Claude Code marketplace. The Anthropic Directory edition at `directory/oci-architect-exam-tutor/` is maintained separately from the generated mirrors. It contains the same study concepts, question IDs and answer keys, but only bundled study text, descriptive source titles, and conceptual Linux examples. External citation URLs and shell examples remain in the general-purpose editions. After editing the root skill/references, run:

```sh
python3 scripts/sync_skill.py
python3 scripts/sync_skill.py --check
```

Commit updated source and generated mirrors together. When updating the Directory edition, editorially adapt the corresponding study files to keep it self-contained and run the check again. The check validates the directory file set, question IDs, answer keys and common prohibited text patterns; it is not Anthropic's official scanner. Both plugin manifests use the same release version; bump both together when publishing a newer edition. The sync check rejects mismatched versions. The packages remain separate to meet each platform's requirements. No Python or scripts are needed to use the skill itself.

## Files

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | Canonical agent tutor instructions |
| [Claude Directory package](directory/oci-architect-exam-tutor/README.md) | Isolated, script-free bundle for the published Claude Directory edition |
| [Marketplace manifest](.claude-plugin/marketplace.json) | Repository-hosted Claude Code plugin catalog |
| [Portable marketplace skill](skills/oci-architect-exam-tutor/SKILL.md) | Skills CLI / GitHub CLI / Claude plugin package |
| [Shared agent package](.claude/skills/oci-architect-exam-tutor/SKILL.md) | Ready-to-use GitHub Copilot / Claude Code skill |
| [Theory](references/theory.md) | Comparison tables and important distinctions |
| [Flashcards](references/flashcards.md) | 50 active-recall cards |
| [Scenarios](references/scenarios.md) | 50 original practice questions |
| [Hard scenario bank](references/hard-scenarios.md) | 60 difficult cases, including 10 integrated expert scenarios; Hard-level practice |
| [Advanced exam scenarios](references/advanced-exam-scenarios.md) | 40 original, difficult mixed-topic scenarios |
| [Volume Intensive](references/volume-intensive.md) | 26 OCI volume cases + 4 supplemental Linux storage cases |
| [Sources](references/sources.md) | Documentation and learning references |

## Privacy

The plugin has no publisher-operated service or telemetry and does not transmit learner data to the publisher. See the [privacy policy](PRIVACY.md) for details.

## Community feedback

If you are studying for the exam, please [open an issue](https://github.com/mathias82/oci-architect-exam-tutor/issues/new) with the skill version, the practice mode, difficult concepts, ambiguous original questions, or documentation-backed corrections. Share aggregate results only if you wish; please do not post protected real-exam questions, screenshots, private scores, or candidate identifiers. There is no obligation to give positive feedback.

## Scope and accuracy

This project is not affiliated with, endorsed by, or certified by Oracle. It does not contain official MyLearn practice questions or real examination questions. The questions are independently authored study scenarios, not exam dumps. No claim is made that the material matches the actual exam difficulty or guarantees a pass. Verify current exam objectives and service behavior in [Oracle MyLearn](https://learn.oracle.com/ols/learning-path/become-an-oci-architect-associate/163512/162234) and [OCI documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm).

Inspired by the source-routing approach in [Oracle Skills](https://github.com/oracle/skills) and the study organization of [Certification Study Library](https://github.com/cterpening/certification-study-library). Third-party documentation remains subject to its own terms. Contributions that improve factual accuracy, scenario quality, or source coverage are welcome. Please include documentation links and avoid protected exam content.

## License

MIT for original repository material; third-party marks and documentation are not relicensed.
