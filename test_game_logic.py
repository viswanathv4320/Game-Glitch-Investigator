from logic_utils import check_guess, update_score, parse_guess, init_high_scores, update_high_score, guess_closeness

def test_parse_guess_valid_within_range():
    ok, value, err = parse_guess("10", 1, 20)
    assert ok is True
    assert value == 10
    assert err is None

def test_parse_guess_decimal_string_edge_case_whole_value():
    ok, value, err = parse_guess("10.0", 1, 20)
    assert ok is False
    assert value is None
    assert err == "That is not a number."

def test_parse_guess_out_of_range_returns_error():
    ok, value, err = parse_guess("25", 1, 20)
    assert ok is False
    assert value is None
    assert "between 1 and 20" in err

def test_parse_guess_not_a_number():
    ok, value, err = parse_guess("abc", 1, 20)
    assert ok is False
    assert value is None
    assert err == "That is not a number."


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


def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    result = check_guess(50, 50)
    assert result[0] == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    result = check_guess(60, 50)
    assert result[0] == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    result = check_guess(40, 50)
    assert result[0] == "Too Low"

def test_update_score_ends_zero_at_minimum_score():
    # Starting score 100, wrong guess reduces -10 each attempt.
    # Score never goes below 0.
    current_score = 100
    attempt_limit = 5

    # wrong attempt 1
    current_score = update_score(current_score, "Too Low", 1, attempt_limit)
    assert current_score == 90

    # wrong attempt 2
    current_score = update_score(current_score, "Too High", 2, attempt_limit)
    assert current_score == 80

    # wrong attempt 3
    current_score = update_score(current_score, "Too High", 3, attempt_limit)
    assert current_score == 70

    # wrong attempt 4
    current_score = update_score(current_score, "Too High", 4, attempt_limit)
    assert current_score == 60

    # wrong attempt 5 is final allowed attempt, score should become 0
    current_score = update_score(current_score, "Too Low", 5, attempt_limit)
    assert current_score == 0

    # extra wrong attempts remain 0
    current_score = update_score(current_score, "Too Low", 6, attempt_limit)
    assert current_score == 0


def test_update_score_win_does_not_change_score():
    current_score = 60
    new_score = update_score(current_score, "Win", 5, 5)
    assert new_score == 60


def test_update_score_attempt_counting_behavior():
    # Attempt count shouldn't affect the per-attempt score deduction logic.
    current_score = 100
    score_after_attempt_1 = update_score(current_score, "Too High", 1, 5)
    score_after_attempt_2 = update_score(score_after_attempt_1, "Too High", 2, 5)
    assert score_after_attempt_2 == 80
    assert score_after_attempt_1 == 90


def test_init_high_scores_values_are_zero():
    hs = init_high_scores()
    assert hs == {"Easy": 0, "Normal": 0, "Hard": 0}


def test_update_high_score_updates_only_if_higher():
    hs = init_high_scores()
    hs = update_high_score(hs, "Normal", 50)
    assert hs["Normal"] == 50
    hs = update_high_score(hs, "Normal", 40)
    assert hs["Normal"] == 50
    hs = update_high_score(hs, "Normal", 70)
    assert hs["Normal"] == 70


def test_guess_closeness_returns_distance_when_ints():
    assert guess_closeness(30, 50) == 20
    assert guess_closeness(55, "50") == 5


def test_guess_closeness_returns_none_for_invalid_secret():
    assert guess_closeness(30, "abc") is None


def test_guess_closeness_returns_none_for_nonint_guess():
    assert guess_closeness("30", 50) is None
