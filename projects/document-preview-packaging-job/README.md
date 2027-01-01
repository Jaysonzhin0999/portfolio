# Document preview packaging job

A Python batch job that builds the pre-rendered "viewing packages" users see when they preview an uploaded document.

> Written from the repository history. No code or internal identifiers are included.

## The problem

Previews have to be built ahead of time by a third-party preview server. Before this job, the work was split across separate flows that were harder to run, retry and monitor.

## What it does

- Takes documents waiting in a processing queue and asks the preview server to build each one's package.
- Polls the server's asynchronous process until it finishes, then updates the queue state.
- Combines two intake sources and two creation flows that used to run separately into a single run.
- Has a reprocess path for failures, with a maximum retry limit so a bad document cannot loop forever.
- Runs as a scheduled, containerised job on Kubernetes.

## What I did

| When | Work |
|---|---|
| Feb 2026 | Checked the job in to the team's batch-jobs service, added the reprocess feature and the retry cap |
| Mar 2026 | Fixed a cross-site scripting finding |
| May 2026 | Tried converting hybrid PDFs through the PDF packaging API, then reverted it and kept the existing queue sweep |
| Jul 2026 | Treated a missing package state as "pending" instead of failing, added diagnostic logging, and sanitised keys from external API responses (CWE-80) |
| Aug 2026 | Fixed the job to poll the correct process endpoint, fixed a runtime error in the JSON helper, and stopped logging request bodies to end log flooding. Raised unit-test coverage to 100%, then fixed static-analysis findings (CWE-73, 117, 918, 259/798) |

Teammates contributed a cross-site scripting remediation in July and later refactors of log and JSON sanitisation.

## Results

- About **30 of the module's 35 commits** are mine.
- **349 test functions** covering the job, at **100% coverage**.
- A single run now replaces what used to be several flows.

## Tech

Python 3, boto3 (object storage), requests, SQL Server, pytest, Docker, Kubernetes (EKS).

## What I took from it

- When an external service is asynchronous, polling the wrong endpoint or treating "not found yet" as a failure causes silent errors. Missing state needs a deliberate meaning.
- Retry loops need a hard ceiling and a way to see what is stuck.
- Logging whole request bodies looks helpful until volume makes the logs useless.
