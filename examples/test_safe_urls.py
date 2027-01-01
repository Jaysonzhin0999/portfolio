import pytest

from safe_urls import build_api_url

BASE = "https://api.example.com/v1"
ALLOWED = frozenset({"api.example.com"})


def test_plain_segments_are_joined():
    assert build_api_url(BASE, "me", "folders", "inbox", allowed_hosts=ALLOWED) == (
        "https://api.example.com/v1/me/folders/inbox"
    )


def test_slashes_in_a_segment_are_encoded_not_followed():
    url = build_api_url(BASE, "folders", "a/b", allowed_hosts=ALLOWED)
    assert url == "https://api.example.com/v1/folders/a%2Fb"


def test_query_and_fragment_characters_are_encoded():
    url = build_api_url(BASE, "x?y=1#z", allowed_hosts=ALLOWED)
    assert "?" not in url and "#" not in url


@pytest.mark.parametrize("bad", ["", ".", ".."])
def test_dot_segments_are_rejected(bad):
    with pytest.raises(ValueError):
        build_api_url(BASE, bad, allowed_hosts=ALLOWED)


def test_non_https_base_is_rejected():
    with pytest.raises(ValueError):
        build_api_url("http://api.example.com/v1", "me", allowed_hosts=ALLOWED)


def test_unlisted_host_is_rejected():
    with pytest.raises(ValueError):
        build_api_url("https://evil.example.net/v1", "me", allowed_hosts=ALLOWED)


def test_numbers_are_accepted_as_segments():
    assert build_api_url(BASE, "items", 42, allowed_hosts=ALLOWED).endswith("/items/42")
