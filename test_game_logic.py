from logic_utils import check_guess, update_score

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

    # wrong attempt 5 should reduce to 50
    current_score = update_score(current_score, "Too Low", 5, attempt_limit)
    assert current_score == 50

    # even extra wrong attempts cap at 0
    current_score = update_score(current_score, "Too Low", 6, attempt_limit)
    assert current_score == 40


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
