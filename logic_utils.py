#FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode. 
# Fixed the bug where the range of numbers was not being set correctly based on difficulty.
def get_range_for_difficulty(difficulty: str):
    """Return (low, high) inclusive range for a given difficulty."""
    if difficulty == "Easy":
        return 1, 20
    if difficulty == "Normal":
        return 1, 50
    if difficulty == "Hard":
        return 1, 100
    return 1, 100

#FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode.
def parse_guess(raw: str, low: int = None, high: int = None):
    """
    Parse user input into an int guess.

    Returns: (ok: bool, guess_int: int | None, error_message: str | None)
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
    if maybe.startswith(('+', '-')):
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

#FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode. 
# Fixed the bug where the hints were reversed (e.g. "Too High" was giving a hint to go higher instead of lower).
def check_guess(guess, secret):
    """
    Compare guess to secret and return (outcome, message).

    outcome examples: "Win", "Too High", "Too Low"
    """
    # Secret can sometimes be stored as a string (for debugging). Normalize if possible.
    try:
        secret_val = int(secret)
    except (TypeError, ValueError):
        secret_val = secret

    if guess == secret_val:
        return "Win", "🎉 Correct!"

    if guess > secret_val:
        return "Too High", "📈 Go LOWER!"

    return "Too Low", "📉 Go HIGHER!"

#FIX: Refactored logic from app.py into logic_utils.py using Copilot Agent mode. 
# Fixed the bug to start score at 100 and reduce by 10 for each wrong attempt, and if the user runs out of attempts without winning, score becomes 0. 
# Also fixed the bug where the score was not being updated correctly based on the attempt number and outcome.
def update_score(current_score: int, outcome: str, attempt_number: int, attempt_limit: int):
    """Update the player's score for an attempt.

    Scoring rules:
    - Start at 100.
    - Each wrong attempt loses 10 points (unless this is the final allowed wrong attempt).
    - On the final wrong allowed attempt, score becomes 0.
    - Score never goes below 0.
    - On a win, score stays as-is.
    """
    if outcome == "Win":
        return current_score

    # If this is the final allowed wrong attempt, game ends with score 0.
    if attempt_number >= attempt_limit:
        return 0

    # Wrong guess penalty for non-final attempts.
    return max(current_score - 10, 0)
