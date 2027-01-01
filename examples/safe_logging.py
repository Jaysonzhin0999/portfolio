"""Neutralise outside text before it is written to a log (log injection, CWE-117).

If a service logs a value it did not control, such as an email subject or an API
field, a newline inside that value can forge a fake log line. This helper turns
control characters into visible escapes and bounds the length.
"""

from __future__ import annotations

_ESCAPES = {"\n": "\\n", "\r": "\\r", "\t": "\\t"}


def safe_log_str(value: object, max_len: int = 200) -> str:
    """Return a single-line, length-bounded string that is safe to log."""
    text = "" if value is None else str(value)
    out = []
    for ch in text:
        if ch in _ESCAPES:
            out.append(_ESCAPES[ch])
        elif ord(ch) < 0x20 or ord(ch) == 0x7F:
            out.append(f"\\x{ord(ch):02x}")
        else:
            out.append(ch)
    cleaned = "".join(out)
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 3] + "..."
