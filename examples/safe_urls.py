"""Build API URLs from untrusted path segments (SSRF and path tampering, CWE-918, CWE-73).

Two rules keep a request on the intended service: only call an allow-listed HTTPS
host, and URL-encode every dynamic segment so it cannot add slashes, dots or a
different host.
"""

from __future__ import annotations

from urllib.parse import quote, urlsplit


def build_api_url(base: str, *segments: object, allowed_hosts: frozenset[str]) -> str:
    """Join a trusted base URL and untrusted segments into one safe URL."""
    parts = urlsplit(base)
    if parts.scheme != "https" or parts.hostname not in allowed_hosts:
        raise ValueError("base URL must use https on an allowed host")

    encoded = []
    for segment in segments:
        text = str(segment)
        if text in {"", ".", ".."}:
            raise ValueError(f"unsafe path segment: {text!r}")
        encoded.append(quote(text, safe=""))

    return base.rstrip("/") + "/" + "/".join(encoded)
