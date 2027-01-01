# Examples

Small, original, tested illustrations of patterns I used in the projects described in [`../projects`](../projects/README.md). They are **written from scratch for this repo** as generic examples. They are not copies of any employer code and contain no internal names.

| File | Pattern | Related finding |
|---|---|---|
| [`safe_logging.py`](safe_logging.py) | Turn control characters in outside text into visible escapes and bound the length before logging | Log injection (CWE-117) |
| [`safe_urls.py`](safe_urls.py) | Allow-list the host, require HTTPS and URL-encode every dynamic path segment | SSRF and path tampering (CWE-918, CWE-73) |
| [`bounded_retry.py`](bounded_retry.py) | Cap attempts per item and cap how many items may wait, so a retry sweep cannot loop or flood a queue | Queue churn in retry loops |

## Run the tests

```bash
pip install pytest
cd examples
python -m pytest
```

There are 23 tests. Each module has a matching `test_*.py` next to it.

## Why these three

They are the fixes I made most often: bounding what reaches the logs, controlling where a request can go, and making retries safe. Each is small enough to read in a minute, and the tests show the failure cases, not only the happy path.

The code in this folder is released under the [MIT License](LICENSE).
