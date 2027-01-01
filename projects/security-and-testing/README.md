# Security fixes and test coverage

How I hardened the batch services described in this repo, using static-analysis findings and coverage-driven testing.

> Written from the repository history. No code or internal identifiers are included.

## Summary

| Service | Test functions | Coverage | Finding classes fixed |
|---|---|---|---|
| Automated daily monitoring | 163 | 87% to 100% (Aug 2026) | CWE-918, 117, 311 |
| Thumbnail processor | 286 | 57% to 100% in three days (Aug 2026) | CWE-73, 80, 117, 532, 918, 259/798 |
| Document preview packaging job | 349 | 100% (Aug 2026) | CWE-80, 73, 117, 918, 259/798 |
| Preview-reprocessing queue processor | 122 | not tracked here | CWE-117 |

## What the findings mean

| CWE | In plain words |
|---|---|
| 73 | A file name or path is controlled by outside input |
| 80 | Script content in outside data can reach a web page (basic XSS) |
| 117 | Outside text written to logs can forge log lines |
| 259, 798 | A password or key is hard-coded |
| 311 | Sensitive data or endpoints are not clearly protected by encryption |
| 532 | Sensitive information ends up in logs |
| 918 | The service can be steered into requesting an attacker's URL (SSRF) |

## How I worked

1. **Triage first.** Each finding was checked against the code. For example, one file-name finding was confirmed as a real issue and fixed at the source.
2. **Fix at the boundary.** Examples: URL-encode an identifier before putting it in a path (SSRF), strip control characters from outside text before logging (log injection), sanitise keys from an external API response (XSS).
3. **Change nothing else.** Fixes were made without changing behaviour, and the existing tests had to keep passing.
4. **Be honest about what a fix does.** Some changes mainly make the scanner's data-flow analysis clear, for example moving an HTTPS base URL into a named constant. I treat those as hygiene, not as proof of a vulnerability.
5. **Tests in small steps.** I raised coverage in several small commits, each reviewable, rather than one large change.

## Tools

I used Claude Code and GitHub Copilot to speed up writing tests and applying fixes. The commits record that, and I reviewed each change and ran the suites before merging.

## Examples

Original, tested examples of three of these patterns (safe logging, safe URL building, bounded retries) are in [../../examples](../../examples/README.md).

## What 100% coverage does and does not mean

It means every line runs under test. It does not mean every behaviour is verified, so I still read the assertions and added cases for failure paths, not only the happy path.
