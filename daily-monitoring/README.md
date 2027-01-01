# Automated daily monitoring

A scheduled service that builds the team's daily monitoring report, replacing a process where someone had to log in to the servers and screenshot every metric by hand.

> **About the sample.** `sample-daily-monitoring-report.xlsx` in this folder is a **synthetic** copy of the report's structure. Every value is made up (example hostnames, documentation-range IPs, generic endpoint names). The real report contains internal server names, IPs and production log lines, so it is deliberately not stored here.

## Before and after

| | Before: manual | Now: automated |
|---|---|---|
| How | Log in to each server, check each metric by hand and screenshot it | A containerised Kubernetes CronJob runs the checks and builds the report |
| When | By hand, by a team member | Twice every weekday by default (08:00 and 18:00, Mon to Fri) |
| Output | Screenshots | One Excel workbook plus an email summary, saved as a timestamped file and a "latest" copy |
| Optional | n/a | Upload to SharePoint through the Microsoft Graph API |

There was also an interim version built on Windows Task Scheduler, PowerShell, Excel COM and Outlook COM. The CronJob removed the dependency on all four, so it no longer needs a Windows machine, and it added Graph API integrations for email parsing and SharePoint upload.

## What the service does

1. Reads the monitoring SQL and runs all of its sections in parallel against SQL Server.
2. Runs the application log queries (AWS CloudWatch Logs Insights, with a weekly rollup and an executive summary).
3. Checks the health of the preview servers (health endpoint, IIS app pool, service state) and collects the dashboard link.
4. Summarises incoming alert emails into an Alert Digest.
5. Builds the Excel workbook, saves it, optionally uploads it to SharePoint, and emails a summary.

## What is in the report

| Sheet | What it shows |
|---|---|
| Deadlock Errors, App API Errors | Errors found in the lookback window, or "No records found" |
| Failed Transactions | Log lines for failed transactions |
| Submission Errors | Timestamped submission error messages |
| App API Performance | Per endpoint: average, minimum and maximum seconds, and request count |
| Daily Monitoring Queries | SQL sections: visits for the last 7 days, successes and failures in the last 24 hours, batch job status, table extractor status, failed preview count, unrestricted files by type |
| Datadog Report | Link to the dashboard |
| Previewer Servers | Per node: status, response time, health endpoint result, IIS app pool and service state |
| Alert Digest | Per alert group: environment, state, type, count, summary, root cause, confidence, immediate actions, preventive measures, impact |

The log-query sheets sit at the front of the workbook. Older reports also had a Newsletter sheet, which has since been removed.

## How to explain it

1. **The problem:** the daily check meant logging in to servers and screenshotting metrics. It was slow, repetitive and easy to skip or get wrong.
2. **The change:** one scheduled job now collects everything in parallel and produces the same report every time.
3. **What you get:** a single workbook with errors, API performance, SQL health sections, server health and an alert digest, plus an email summary, twice a weekday.
4. **How it was kept healthy:** security findings were fixed (SSRF, log injection and missing-encryption issues) and unit-test coverage was raised from 87% to 100%.
5. **What it does not do:** it reports, it does not fix. A person still decides what to do about an error.

## Credit

The service is maintained by a small team. The CronJob conversion, the CloudWatch integration, the security fixes and the test coverage work were done by the repository owner. The Alert Digest sheet and the newsletter change were added by teammates.
