from safe_logging import safe_log_str


def test_newlines_cannot_forge_a_second_log_line():
    forged = "ok\nERROR admin logged in"
    result = safe_log_str(forged)
    assert "\n" not in result
    assert result == "ok\\nERROR admin logged in"


def test_carriage_return_and_tab_are_escaped():
    assert safe_log_str("a\r\nb\tc") == "a\\r\\nb\\tc"


def test_other_control_characters_become_hex_escapes():
    assert safe_log_str("x\x00y\x7fz") == "x\\x00y\\x7fz"


def test_none_becomes_empty_string():
    assert safe_log_str(None) == ""


def test_non_strings_are_converted():
    assert safe_log_str(42) == "42"


def test_long_values_are_truncated_with_marker():
    result = safe_log_str("a" * 500, max_len=20)
    assert len(result) == 20
    assert result.endswith("...")


def test_short_values_are_untouched():
    assert safe_log_str("hello world") == "hello world"
