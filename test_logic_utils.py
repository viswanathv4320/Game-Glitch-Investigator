from logic_utils import parse_guess


def test_parse_guess_none_returns_enter_a_guess():
    ok, value, err = parse_guess(None, 1, 20)
    assert ok is False
    assert value is None
    assert err == "Enter a guess."


def test_parse_guess_empty_string_returns_enter_a_guess():
    ok, value, err = parse_guess("", 1, 20)
    assert ok is False
    assert value is None
    assert err == "Enter a guess."


def test_parse_guess_whitespace_string_returns_enter_a_guess():
    ok, value, err = parse_guess("   ", 1, 20)
    assert ok is False
    assert value is None
    assert err == "Enter a guess."


def test_parse_guess_with_leading_trailing_space_returns_whole_number_prompt():
    ok, value, err = parse_guess(" 10 ", 1, 20)
    assert ok is False
    assert value is None
    assert err == "Enter a whole number between 1 and 20."


def test_parse_guess_float_string_declined_as_not_number():
    ok, value, err = parse_guess("10.0", 1, 20)
    assert ok is False
    assert value is None
    assert err == "That is not a number."


def test_parse_guess_non_integer_float_declined_as_not_number():
    ok, value, err = parse_guess("10.5", 1, 20)
    assert ok is False
    assert value is None
    assert err == "That is not a number."


def test_parse_guess_alpha_string_declined():
    ok, value, err = parse_guess("abc", 1, 20)
    assert ok is False
    assert value is None
    assert err == "That is not a number."


def test_parse_guess_negative_in_range_valid():
    ok, value, err = parse_guess("-5", -10, 10)
    assert ok is True
    assert value == -5
    assert err is None


def test_parse_guess_negative_out_of_range_declined():
    ok, value, err = parse_guess("-15", -10, 10)
    assert ok is False
    assert value is None
    assert "between -10 and 10" in err


def test_parse_guess_large_value_out_of_range_declined():
    ok, value, err = parse_guess("999999", 1, 100)
    assert ok is False
    assert value is None
    assert "between 1 and 100" in err


def test_parse_guess_valid_integer_within_range():
    ok, value, err = parse_guess("20", 1, 20)
    assert ok is True
    assert value == 20
    assert err is None
