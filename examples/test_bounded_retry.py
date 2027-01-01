from bounded_retry import QueueItem, select_retries


def items(*specs):
    return [QueueItem(id=i, attempts=a, status=s) for i, a, s in specs]


def ids(result):
    return [i.id for i in result]


def test_only_failed_items_are_retried():
    queue = items(("a", 0, "new"), ("b", 1, "failed"), ("c", 0, "done"))
    assert ids(select_retries(queue, max_attempts=3, max_pending=10, pending_now=0)) == ["b"]


def test_items_at_the_attempt_ceiling_are_never_retried():
    queue = items(("a", 3, "failed"), ("b", 5, "failed"), ("c", 2, "failed"))
    assert ids(select_retries(queue, max_attempts=3, max_pending=10, pending_now=0)) == ["c"]


def test_retries_never_exceed_the_room_left_in_the_queue():
    queue = items(("a", 0, "failed"), ("b", 0, "failed"), ("c", 0, "failed"))
    assert len(select_retries(queue, max_attempts=3, max_pending=5, pending_now=3)) == 2


def test_a_full_queue_gets_no_retries():
    queue = items(("a", 0, "failed"))
    assert select_retries(queue, max_attempts=3, max_pending=5, pending_now=5) == []
    assert select_retries(queue, max_attempts=3, max_pending=5, pending_now=9) == []


def test_least_retried_items_go_first():
    queue = items(("a", 2, "failed"), ("b", 0, "failed"), ("c", 1, "failed"))
    assert ids(select_retries(queue, max_attempts=3, max_pending=10, pending_now=0)) == ["b", "c", "a"]


def test_ties_are_ordered_by_id_so_results_are_stable():
    queue = items(("z", 1, "failed"), ("m", 1, "failed"))
    assert ids(select_retries(queue, max_attempts=3, max_pending=10, pending_now=0)) == ["m", "z"]


def test_empty_input_returns_empty_list():
    assert select_retries([], max_attempts=3, max_pending=10, pending_now=0) == []
