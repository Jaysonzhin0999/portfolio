"""Pick failed queue items to retry without looping forever or flooding the queue.

Queue processors usually fail in loops, not in single errors. Two guards stop that:
a hard ceiling on attempts per item, and a limit on how many items may be waiting
at once, so a retry sweep can never refill the queue faster than it drains.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class QueueItem:
    id: str
    attempts: int
    status: str  # "new", "failed" or "done"


def select_retries(
    items: Iterable[QueueItem],
    *,
    max_attempts: int,
    max_pending: int,
    pending_now: int,
) -> list[QueueItem]:
    """Return the failed items that may be retried in this sweep.

    Items at or over ``max_attempts`` are never returned. At most
    ``max_pending - pending_now`` items are returned, least-retried first, so one
    stubborn item cannot starve the others.
    """
    room = max(0, max_pending - pending_now)
    eligible = [i for i in items if i.status == "failed" and i.attempts < max_attempts]
    eligible.sort(key=lambda i: (i.attempts, i.id))
    return eligible[:room]
