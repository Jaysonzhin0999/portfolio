# AC/DC pipeline simulation: presenter guide

An interactive walkthrough of the AC/DC flow (Acceptance Criteria to Deployable Code): a story goes from Azure DevOps through `/prebuild`, `/update-spec`, `/build` and `/pr` to two human-approved pull requests, with VS Code talking to Azure DevOps through an MCP server.

> **Credit and scope.** AC/DC is a team-built toolkit. I contributed to it (token-optimisation changes) and built this simulation of the flow. The simulation is a recreation for explaining the process: organisation, project, repository and story names are placeholders, and nothing in it is connected to a real system.

![Manual vs AC/DC](screenshots/1-manual-vs-acdc.png)

| Sprint Board | Agent Run (VS Code) | Pull Request |
|---|---|---|
| ![Sprint board](screenshots/2-sprint-board.png) | ![Agent Run](screenshots/3-agent-run.png) | ![Pull Request](screenshots/4-pull-request.png) |

**To open it:** clone this repo and open `acdc-simulation/acdc-pipeline-simulation.html` in a browser. No server, no install, no network needed.

## 1. What you are showing

It is a **scripted replay**. Nothing calls Azure DevOps or an AI model. The step order, prompts, tool names, file layout and report formats follow the real command files. The numbers and names are made up.

| Real (follows the toolkit) | Illustrative (made up for the demo) |
|---|---|
| Command steps and their order | Milliseconds, token counts, test pass counts |
| What each command asks you | PR numbers, test case IDs, line counts in diffs |
| MCP tool names and read/write split | Org, project and story content |
| Spec header, CHANGELOG and adversarial review formats | Names: none shown, roles only (Developer, QE, Team Lead, Tech Arch Lead) |
| The gates: `/build` stops until the Spec PR is merged | Which tests pass and how many |

Say this out loud early. It keeps the audience from asking "is this live?".

## 2. Controls cheat sheet

| Control | What it does |
|---|---|
| **Sprint Board / Agent Run / Pull Request** tabs | The three apps. A dot on a tab means the next step happens there. |
| Progress strip (top) | Setup, Intake, QE (dashed, any time), Spec, Spec PR, Build, Code PR, Merged. "Next: ..." names who acts next. |
| **Manual vs AC/DC** | Reopens the before/after panel. It opens once on load. |
| Command chips (Agent Run) | `install.ps1`, `/prebuild`, `/qe`, `/update-spec`, `/build`, `/pr`. The highlighted one is the suggested next. |
| **Run** button | Plays the command. While it plays it becomes **Skip animation**. |
| MCP strip + **How it connects** | Live bridge: Claude Code, MCP server, Azure DevOps. Blue packet = read, yellow = write. |
| **MCP Log** / **MCP Tools** (bottom panel) | Every call made so far, and the tools the server exposes with the ones AC/DC uses. |
| Dark pill at the bottom | The narrator. Its button jumps to the next place to look. |
| **Approve** then **Complete** (PR tab) | Merges the PR and moves the story forward. |
| **Reset** | Starts over. |

## 3. Talk track

Each step: what to **do**, what to **say**, what to **point at**.

1. **Open on "What AC/DC replaces".**
   Say: "Same story, two ways of working. The manual side is what we all do today. The right side is the command that replaces each step." Point at the footer: humans still decide, AC/DC removes the busywork between decisions. Click *Start the walkthrough*.

2. **Sprint Board.**
   Say: "A normal ADO board. This story is Ready for Dev." Open the card. Point out: ACs are unscored, no comments, no PRs, no test cases. Say: "Remember this card, it will change as we go." Close it.

3. **Agent Run: setup (optional, explains the plumbing).**
   Point at the Explorer: two roots, the target repo and the AC/DC framework folder. Click `install.ps1`. Say: "Run once per repo. It only writes config into the target: `.mcp.json`, `azdo-settings.json`, `CLAUDE.md`. The commands stay in the framework folder." Run it. Point at the MCP strip: still grey, the server has not started. Click *How it connects* and read the four steps.

4. **`/prebuild`.**
   Run it. Point at: the MCP strip lighting up on the first call (the server starts, using your `az login` session), reads first then one write, the attachment question, the AC scores, and `spec.MD` appearing in the editor. Open the **MCP Log** tab. Say: "Every ADO call is listed here, read or write." Click the narrator button to run `/qe`.

5. **`/qe` (parallel).**
   Say: "QE can run this any time. It never blocks dev, and it has its own approval gate before anything is written." Point at `Approve? (Yes / No / Edit)`. Switch to the board and open the story: readiness and test case comments, test cases linked.

6. **`/update-spec`.**
   Point at: the plain-English input, the **clarifying question** (it asks instead of guessing), the `[UI]` tags, the connected tests it found, the five-criteria adversarial review, the target-branch question, and the Spec PR write.

7. **The gate (best moment of the demo).**
   Before approving anything, select `/build` and run it. It stops: "Team Lead must approve Spec PR in ADO first." Say: "The tool refuses to build until a human has approved the spec."

8. **Pull Request tab: Spec PR.**
   Read the description: requirements and the adversarial report. Click *Approve as Team Lead*, then *Complete*. Go back to the board: the card moved to **In Dev**.

9. **`/build`.**
   Point at: the confirm box, the branch confirmation, generated files marked **U** (new) and **M** (modified) in the Explorer, and tests running per file. Point at the warning "Tests not in spec": it is flagged, not silently edited.

10. **`/pr`.**
    Point at: the changes summary, the six-criteria code review (with a **Test Impact** warning), the optional Security Suite prompt (skipped here because it is UI-only), the commit prompt and the Code PR write.

11. **Pull Request tab: Code PR.**
    Show the description, Files tab and policies. Click *Approve as Tech Arch Lead*, then *Complete*.

12. **Close.**
    Open the story: comments, linked PRs, ADO test cases, unit tests. Open **MCP Tools** and say how many of the server's tools the flow actually uses. Finish with three points:
    - Humans still make the decisions (ACs, Spec PR, Code PR).
    - AC/DC removes the busywork between them.
    - MCP does the plumbing, and every change is traceable on the story.

### Short version
Skip steps 3, 5, 7 and the Files tab. Open the board, run `/prebuild`, `/update-spec`, approve the Spec PR, `/build`, `/pr`, approve the Code PR.

## 4. Running the real flow

**Prerequisites:** VS Code, Claude Code (or GitHub Copilot Chat), Node.js (for `npx`), Azure CLI, and access to your Azure DevOps project.

1. From the framework folder: `.\install.ps1 -TargetRepo "C:\path\to\repo"`. It asks for the ADO project and writes `.mcp.json`, `.claude/azdo-settings.json` and the `CLAUDE.md` section.
2. `az login`. The MCP server reuses this session, so no keys are stored.
3. Open VS Code with **two folders**: the target repo and the framework folder (commands and skills live in the framework).
4. Once per repo: `/scan-repo` to generate `.github/instructions/project.instructions.md`.
5. Per story:

   | Step | Command | Who |
   |---|---|---|
   | Score ACs, create the spec | `/prebuild <id>` | Dev |
   | Readiness and test cases (any time) | `/qe <id>` | QE |
   | Add requirements, open Spec PR | `/update-spec <id>` | Dev |
   | Approve and merge Spec PR | in Azure DevOps | Team Lead |
   | Generate code and tests | `/build <id>` | Dev |
   | Review and open Code PR | `/pr <id>` | Dev |
   | Approve and merge Code PR | in Azure DevOps | Tech Arch Lead |

6. Bug, incident or security finding: use `/prebuild-ops <id>` instead of `/prebuild`.
7. When things change: ACs change, re-run `/prebuild`. Requirements change, re-run `/update-spec` (new Spec PR). After a bug fix, re-run `/build`. Log a defect with `/bug <id>`.

## 5. Questions you may get

- **Does it write to Azure DevOps without asking?** No. Each write sits behind a prompt: posting the AC report, `/qe` approval, creating each PR. Reads are free.
- **Does the AI approve anything?** No. A human approves the Spec PR and the Code PR in Azure DevOps.
- **What if the ACs or requirements change?** Re-run `/prebuild` or `/update-spec`. The spec stays the source of truth.
- **Where do the commands live?** In the framework folder, opened next to the target repo. The target repo only gets config.
- **What about security review?** `/pr` offers the Security Suite as an optional, user-confirmed step on the diff. It is never run at intake.
- **How is access controlled?** The MCP server acts as the signed-in user via `az login`, so ADO permissions apply as normal.
- **Why does `/build` refuse to run?** By design: it requires the Spec PR to be merged.

## 6. Related work

See the [portfolio overview](../README.md) for the other work: [`projects/`](../projects/README.md) for case studies, [`examples/`](../examples/README.md) for small tested code examples, [`daily-monitoring/`](../daily-monitoring/README.md) for a write-up of the monitoring report with a synthetic sample.

## 7. Not covered by the simulation

`/scan-repo`, `/bug`, `/prebuild-ops`, `/review-spec`, Greenfield mode, SQL requirements, the overwrite prompt in `install.ps1` when `copilot-instructions.md` already exists, and the full Security Suite run.
