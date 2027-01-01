# Jayson Banjawan: portfolio

[![examples-tests](https://github.com/Jaysonzhin0999/portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/Jaysonzhin0999/portfolio/actions/workflows/tests.yml)

Software engineer working across Angular, Python, SQL Server and AWS, with a focus on automation and AI-assisted development. This repo collects write-ups, tested examples and an interactive demo of my work.

**Contact:** Jaysonzhin09@gmail.com | [LinkedIn](https://www.linkedin.com/in/jayson-banjawan-0b847b28b) | Manila, Philippines

## At a glance

- **Role:** Software Engineer, 2+ years in enterprise delivery (Angular front end, Python batch services, SQL Server)
- **Strengths:** automation, test coverage, security fixes, AI-assisted development (Claude Code, GitHub Copilot, MCP)
- **Open to:** AI-assisted development and automation roles
- **Based in:** Manila, Philippines

> Work from my employer is described as **case studies only**. No source code, data, hostnames or internal identifiers are included, and teammates are credited by role. Figures come from repository history and test suites as of December 2026.

## What is here

| Folder | What it is |
|---|---|
| [`projects/`](projects/README.md) | Case studies: the monitoring service, a document preview packaging job, a thumbnail processor, security and testing work, and a dependency remediation across four services |
| [`examples/`](examples/README.md) | Small original code examples with 23 tests: safe logging, safe URL building, bounded retries |
| [`acdc-simulation/`](acdc-simulation/README.md) | An interactive simulation of a spec-driven development flow: Azure DevOps, VS Code and an MCP server. Open the HTML file in a browser |
| [`daily-monitoring/`](daily-monitoring/README.md) | A write-up of an automated monitoring report, with a synthetic sample workbook |

## Highlights
- **Automated daily monitoring.** A scheduled service that replaced manual server checks and screenshots. 163 tests, with coverage taken from 87% to 100%.
- **Thumbnail processor.** Coverage taken from 57% to 100% in three days, with 286 tests, and a fix for an infinite retry loop.
- **Document preview packaging job.** Brought into the team's batch-jobs service, with 349 tests at 100% coverage.
- **Dependency remediation.** 57 scanner findings across four services cleared to no critical or high in the pipeline scans.
- **Spec-driven development simulation.** A walkthrough of a flow from acceptance criteria to two human-approved pull requests, built from the real command steps.

## How I work with AI tools

I use Claude Code and GitHub Copilot to write tests, refactor and fix scan findings, and I build reusable skills and connect tools through MCP. I treat AI output as a draft: I review it and run the tests before anything is merged.

## Certifications

- **Claude Certified Associate - Foundations**, Anthropic, Dec 2026. [Verify on Credly](https://www.credly.com/badges/7319401f-c7da-4b8f-80eb-3c707016be07)
- **GitHub Copilot Certified**, Microsoft, Aug 2026. [Verify on Microsoft Learn](https://learn.microsoft.com/en-us/users/banjawanjayson-9212/credentials/b827ff4a7166e796?ref=https%3A%2F%2Fwww.credential.net%2F)

## How to check what is here

- **Run it yourself:** the code in [`examples/`](examples/README.md) is original and has 23 tests (`pip install pytest`, then `python -m pytest` inside `examples/`). The simulation in [`acdc-simulation/`](acdc-simulation/README.md) opens in any browser with no install.
- **Employer work cannot be shown as code.** The case studies in [`projects/`](projects/README.md) are written from repository history, with no code or internal names. I am happy to walk through the real work, and the reasoning behind it, in an interview.
- **Certifications** above link to the issuers' own verification pages.