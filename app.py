import random
import streamlit as st
from logic_utils import (
    get_range_for_difficulty,
    parse_guess,
    check_guess,
    update_score,
    init_high_scores,
    update_high_score,
)

st.set_page_config(page_title="Glitchy Guesser", page_icon="🎮")

st.title("🎮 Game Glitch Investigator")
st.caption("An AI-generated guessing game. Something is off.")

st.sidebar.header("Settings")

def reset_game():
    st.session_state.secret = random.randint(*get_range_for_difficulty(st.session_state.difficulty))
    st.session_state.attempts = 0
    st.session_state.score = 100
    st.session_state.status = "playing"
    st.session_state.history = []
    st.session_state.guess_history = []
    st.session_state.guess_input = ""
    st.session_state.latest_message = ""
    st.session_state.latest_message_type = ""


difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Normal", "Hard"],
    index=1,
    key="difficulty",
    on_change=reset_game,
)

# Attempt limits: Easy has most, then Normal, then Hard
attempt_limit_map = {
    "Easy": 10,
    "Normal": 7,
    "Hard": 5,
}
attempt_limit = attempt_limit_map[difficulty]
low, high = get_range_for_difficulty(difficulty)


def reset_game():
    st.session_state.secret = random.randint(*get_range_for_difficulty(st.session_state.difficulty))
    st.session_state.attempts = 0
    st.session_state.score = 100
    st.session_state.status = "playing"
    st.session_state.history = []
    st.session_state.guess_history = []
    st.session_state.guess_input = ""
    st.session_state.latest_message = ""
    st.session_state.latest_message_type = ""

st.sidebar.caption(f"Range: {low} to {high}")
st.sidebar.caption(f"Attempts allowed: {attempt_limit}")

if "high_scores" not in st.session_state:
    st.session_state.high_scores = init_high_scores()

with st.sidebar.expander("High Scores", expanded=True):
    for diff in ["Easy", "Normal", "Hard"]:
        score_label = st.session_state.high_scores.get(diff, 0)
        st.write(f"{diff}: {score_label}")

if "secret" not in st.session_state:
    st.session_state.secret = random.randint(low, high)

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "score" not in st.session_state:
    st.session_state.score = 100

if "status" not in st.session_state:
    st.session_state.status = "playing"

if "history" not in st.session_state:
    st.session_state.history = []

if "guess_history" not in st.session_state:
    st.session_state.guess_history = []

if "guess_input" not in st.session_state:
    st.session_state.guess_input = ""
if "latest_message" not in st.session_state:
    st.session_state.latest_message = ""
if "latest_message_type" not in st.session_state:
    st.session_state.latest_message_type = ""

st.subheader("Make a guess")

st.info(
    f"Guess a number between {low} and {high}. "
    f"Attempts left: {attempt_limit - st.session_state.attempts}"
)

with st.expander("Developer Debug Info"):
    st.write("Secret:", st.session_state.secret)
    st.write("Attempts:", st.session_state.attempts)
    st.write("Score:", st.session_state.score)
    st.write("Difficulty:", difficulty)
    st.write("History:", st.session_state.history)

with st.sidebar.expander("Guess History", expanded=False):
    if not st.session_state.guess_history:
        st.write("No guesses yet.")
    else:
        st.write("Attempt | Guess | Result")
        for entry in st.session_state.guess_history:
            st.write(f"{entry['attempt']} | {entry['guess']} | {entry['result']}")

def process_guess():
    raw_guess = st.session_state.guess_input
    st.session_state.attempts += 1

    ok, guess_int, err = parse_guess(raw_guess, low, high)
    if not ok:
        st.session_state.history.append(raw_guess)
        st.session_state.guess_history.append(
            {
                "attempt": st.session_state.attempts,
                "guess": raw_guess,
                "result": "Invalid",
            }
        )
        st.session_state.latest_message = err
        st.session_state.latest_message_type = "error"
        return

    st.session_state.history.append(guess_int)
    if st.session_state.attempts % 2 == 0:
        secret = str(st.session_state.secret)
    else:
        secret = st.session_state.secret

    outcome, message = check_guess(guess_int, secret)
    if outcome == "Win":
        result_text = "Correct"
    elif outcome == "Too High":
        result_text = "Too high"
    else:
        result_text = "Too low"

    st.session_state.guess_history.append(
        {
            "attempt": st.session_state.attempts,
            "guess": guess_int,
            "result": result_text,
        }
    )

    if st.session_state.show_hint:
        st.session_state.latest_message = message
        st.session_state.latest_message_type = "warning"

    st.session_state.score = update_score(
        current_score=st.session_state.score,
        outcome=outcome,
        attempt_number=st.session_state.attempts,
        attempt_limit=attempt_limit,
    )

    if outcome == "Win":
        st.session_state.high_scores = update_high_score(
            st.session_state.high_scores,
            difficulty,
            st.session_state.score,
        )
        st.session_state.status = "won"
        st.session_state.latest_message = (
            f"You won! The secret was {st.session_state.secret}. "
            f"Final score: {st.session_state.score}"
        )
        st.session_state.latest_message_type = "success"
        st.balloons()
    else:
        if st.session_state.attempts >= attempt_limit:
            st.session_state.status = "lost"
            st.session_state.latest_message = (
                f"Out of attempts! The secret was {st.session_state.secret}. "
                f"Final score: {st.session_state.score}"
            )
            st.session_state.latest_message_type = "error"


raw_guess = st.text_input(
    "Enter your guess:",
    key="guess_input",
)

col1, col2, col3 = st.columns(3)
with col1:
    submit = st.button("Submit Guess 🚀", on_click=process_guess)
with col2:
    new_game = st.button("New Game 🔁", on_click=reset_game)
with col3:
    show_hint = st.checkbox("Show hint", value=True, key="show_hint")

if st.session_state.latest_message:
    if st.session_state.latest_message_type == "error":
        st.error(st.session_state.latest_message)
    elif st.session_state.latest_message_type == "warning":
        st.warning(st.session_state.latest_message)
    elif st.session_state.latest_message_type == "success":
        st.success(st.session_state.latest_message)

if st.session_state.status != "playing":
    if st.session_state.status == "won":
        st.success("You already won. Start a new game to play again.")
    else:
        st.error("Game over. Start a new game to try again.")
    st.stop()

st.divider()
st.caption("Built by an AI that claims this code is production-ready.")
