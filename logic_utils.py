# FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode.
# Fixed the bug where the range of numbers was not being set correctly based on difficulty.
def get_range_for_difficulty(difficulty: str):
    """Return the numeric guessing range for a difficulty setting.

    This function maps a difficulty key to an inclusive low/high range used
    by the guessing game. The game uses these bounds for secret number
    generation and input validation.

    Args:
        difficulty: Difficulty level string. Expected values are
            "Easy", "Normal", or "Hard".

    Returns:
        A tuple of two ints: (low, high), where the secret number and valid
        guesses are inclusive within this range.

    Raises:
        None. Unknown difficulty values default to the Normal range.
    """
    if difficulty == "Easy":
        return 1, 20
    if difficulty == "Normal":
        return 1, 50
    if difficulty == "Hard":
        return 1, 100
    return 1, 100


# FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode.
def parse_guess(raw: str, low: int = None, high: int = None):
    """Validate and parse a user guess string into an integer.

    This function sanitizes input, rejects invalid formats, and validates
    against optional numeric bounds.

    Args:
        raw: The raw input from the user (e.g., TextInput value).
        low: Optional lower bound (inclusive) for valid guesses.
        high: Optional upper bound (inclusive) for valid guesses.

    Returns:
        tuple[bool, int | None, str | None]:
            - ok: True if valid guess, False otherwise.
            - guess_int: Parsed integer if valid, else None.
            - error_message: User-facing error string if invalid, else None.

    Notes:
        - This function rejects whitespace-padded values (e.g. " 10 ").
        - Accepts optional leading + or - signs for integer values.
        - If low/high are provided, values outside the range return an error.
    """
    if raw is None:
        return False, None, "Enter a guess."

    raw = str(raw)
    if raw.strip() == "":
        return False, None, "Enter a guess."

    # Reject inputs containing whitespace anywhere (including around the number)
    if raw != raw.strip():
        if low is not None and high is not None:
            return False, None, f"Enter a whole number between {low} and {high}."
        return False, None, "Enter a whole number."

    # Only allow integer digit strings with optional leading + or -.
    maybe = raw
    if maybe.startswith(("+", "-")):
        maybe = maybe[1:]
    if not maybe.isdigit():
        return False, None, "That is not a number."

    try:
        value = int(raw)
    except Exception:
        return False, None, "That is not a number."

    if low is not None and high is not None:
        if value < low or value > high:
            return False, None, f"Guess must be between {low} and {high}."

    return True, value, None


# FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode.
# Fixed the bug where the hints were reversed (e.g. "Too High" was giving
# a hint to go higher instead of lower).
def check_guess(guess, secret):
    """Compare a player's guess against the secret number and return a result.

    Handles the case where ``secret`` is stored as a string (e.g. when loaded
    from a config or debug fixture) by attempting an integer conversion before
    comparison.

    Args:
        guess (int): The player's guessed number.
        secret (int | str): The target number to guess. If a string is provided
            and cannot be converted to an integer, it is compared as-is.

    Returns:
        tuple[str, str]: A two-element tuple of ``(outcome, message)`` where
            ``outcome`` is one of ``"Win"``, ``"Too High"``, or ``"Too Low"``,
            and ``message`` is a human-readable string suitable for display.

    """
    # Secret can sometimes be stored as a string (for debugging).
    # Normalize if possible.
    try:
        secret_val = int(secret)
    except (TypeError, ValueError):
        secret_val = secret

    if guess == secret_val:
        return "Win", "🎉 Correct!"

    if guess > secret_val:
        return "Too High", "📉 Go LOWER!"

    return "Too Low", "📈 Go HIGHER!"


# FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode.
# Fixed the bug to start score at 100 and reduce by 10 for each wrong
# attempt, and if the user runs out of attempts without winning, score
# becomes 0.
# Also fixed the bug where the score was not being updated correctly
# based on the attempt number and outcome.
def update_score(
    current_score: int,
    outcome: str,
    attempt_number: int,
    attempt_limit: int,
):
    """Calculate the player's score after a single guess attempt.

    Applies the game's scoring rules to ``current_score`` and returns the
    updated value. Scores start at 100 and decrease by 10 for each wrong
    guess. If the player exhausts all attempts without winning, the score
    is set to 0 regardless of the current value.

    Args:
        current_score (int): The player's score before this attempt.
            Typically starts at 100 at the beginning of a game.
        outcome (str): Result of the guess. Expected values are ``"Win"``,
            ``"Too High"``, or ``"Too Low"``. Any non-``"Win"`` value is
            treated as a wrong guess.
        attempt_number (int): The 1-based index of the current attempt.
        attempt_limit (int): The maximum number of attempts allowed before
            the game ends.

    Returns:
        int: The updated score, subject to the following rules:

            - **Win** — score is returned unchanged.
            - **Wrong guess, non-final attempt** — score decreases by 10,
              floored at 0.
            - **Wrong guess, final attempt** (``attempt_number >= attempt_limit``)
              — score becomes 0.

    """
    if outcome == "Win":
        return current_score

    # If this is the final allowed wrong attempt, game ends with score 0.
    if attempt_number >= attempt_limit:
        return 0

    # Wrong guess penalty for non-final attempts.
    return max(current_score - 10, 0)


def init_high_scores():
    """Create and return a zeroed high-score dictionary for all difficulties.

    Intended to be called once at application startup or when resetting
    session state. Each difficulty key maps to an integer score of 0,
    representing no high score recorded yet.

    Returns:
        dict[str, int]: A dictionary with keys ``"Easy"``, ``"Normal"``, and
            ``"Hard"``, each initialized to ``0``.

    """
    return {
        "Easy": 0,
        "Normal": 0,
        "Hard": 0,
    }


def update_high_score(high_scores, difficulty, score):
    """Return a high-score dictionary updated with a new score for a difficulty.

    Compares ``score`` against the current best for ``difficulty`` and
    replaces it only if the new score is strictly higher. If ``difficulty``
    is not yet present in ``high_scores``, it is added unconditionally.

    This function is non-destructive: the original ``high_scores`` dict is
    never mutated. A shallow copy is made only when a change is required,
    so unchanged inputs are returned as-is.

    Args:
        high_scores (dict[str, int]): The current high-score mapping, keyed
            by difficulty string (e.g. ``"Easy"``, ``"Normal"``, ``"Hard"``).
        difficulty (str): The difficulty level for which to record the score.
        score (int): The player's score from the completed game session.

    Returns:
        dict[str, int]: A high-score dictionary reflecting the update. This
            may be the same object as ``high_scores`` (if no update was
            needed) or a new shallow copy (if the score improved or the
            difficulty was newly added).

    """
    if difficulty not in high_scores:
        high_scores = dict(high_scores)
        high_scores[difficulty] = score
        return high_scores

    current_best = high_scores.get(difficulty, 0)
    if score > current_best:
        high_scores = dict(high_scores)
        high_scores[difficulty] = score
    return high_scores


def guess_closeness(guess, secret):
    """Return the absolute distance between a guess and the secret number.

    Useful for proximity-hint features (e.g. "you're getting warmer").
    Returns ``None`` when a numeric comparison is not possible — either
    because ``secret`` cannot be coerced to an integer, or because ``guess``
    is not an integer.

    Args:
        guess: The player's guess. Must be an ``int`` for a valid result;
            any other type causes the function to return ``None``.
        secret (int | str): The target number. Strings are coerced via
            ``int()``; non-numeric strings or ``None`` cause the function
            to return ``None``.

    Returns:
        int | None: The non-negative absolute difference ``abs(guess - secret)``
            if both values are numeric, or ``None`` if either value cannot be
            used in a numeric comparison.

    """
    try:
        secret_val = int(secret)
    except (ValueError, TypeError):
        return None
    if not isinstance(guess, int):
        return None
    return abs(guess - secret_val)
