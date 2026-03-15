# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

When the game was first executed, several issues were noticeable in the gameplay logic and UI behavior.

**Bugs observed:**

- **Incorrect hint direction**  
  The hint logic was reversed. When the secret number was actually higher than the user's guess, the game displayed "Go Lower" instead of "Go Higher".

- **New Game button did not reset the game properly**  
  Clicking the **New Game** button generated a new secret number, but other game state elements were not reset.  
  The guess history remained from the previous round, and the game was not fully cleared for a fresh start.

- **Difficulty level text inconsistency**  
  When selecting **Hard** difficulty, the sidebar correctly showed the range as **1–50**, but the main screen still displayed the message **"Select a number from 1 to 100"**, causing confusion about the valid guessing range.

- **Inconsistent attempt limits across difficulty levels**  
  The number of allowed attempts did not appear to match the intended difficulty settings. The ranges and attempt counts for **Normal** and **Hard** difficulty were inconsistent with the expected design (Normal should use a smaller range than Hard).


Need 
---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
Copilot 

- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
### Example of a correct AI suggestion

**Prompt**  
Refactor `update_score` function to `logic_utils.py` from `app.py`, fixing the bug that is mentioned. Update `app.py` to call the function from `logic_utils.py`. Also add logic so that if all attempts are used and the user has not guessed the secret number, the player receives 0 points.

**AI Suggestion**  
The agent refactored the `update_score` function into `logic_utils.py` and updated `app.py` to call the function from there. It also corrected variable references across the code. For example, the number range prompt was changed from the hardcoded text **"guess the number between 0 and 100"** to dynamic `{low}` and `{high}` variables so that the correct range is displayed for each difficulty level.

Additionally, the agent introduced an `attempt_limit` variable tied to the selected difficulty level. This value was passed into `update_score` so that scoring is calculated relative to the allowed number of attempts. If a player uses all attempts without guessing the correct number, the score is set to **0 points**.

The fix was verified by:
- Writing a `pytest` test script
- Running the Streamlit application and manually testing the gameplay behavior

### Example of an incorrect or misleading AI suggestion

**Prompt**  
Generate a pytest case in `test/test_game_logic.py` to test the fix that you have made.

**AI Suggestion**  
The AI generated a test script, but when running `pytest`, the tests failed with assertion errors.

After reviewing the code, it was found that the `check_guess` function in `logic_utils.py` returns a **tuple** (for example `('Win', '🎉 Correct!')`). However, the generated tests were comparing the result against a **plain string** such as `"Win"`.

This caused the assertions to fail.

To fix the issue, the following prompt was used:

**Follow-up Prompt**  
The pytest tests are failing with assertion errors because `check_guess` returns a tuple, but the tests are comparing against a plain string. Update the assertions in `test_game_logic.py` to check `result[0]` instead.

After this correction, the AI updated the test script and all **four tests passed successfully when running pytest**.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
Asked agent to generate more test cases specific to the bugs to see if its really fixed. And also checked manually in the Streamlit application. 
- Describe at least one test you ran (manual or using pytest)  
  and what it showed you about your code.
One test I ran was test_update_score_ends_zero_at_minimum_score() using pytest. This test simulates multiple wrong guesses and checks how the score changes after each attempt. Running this test helped verify that the update_score() function correctly reduces the score by 10 points for each wrong guess and ensures that the score does not go below zero. It confirmed that the scoring logic behaves as expected across multiple attempts.
    
- Did AI help you design or understand any tests? How?
I used the Copilot Agent in VS Code while refactoring some of the game logic into logic_utils.py. After writing the update_score function, I asked Copilot to generate pytest tests to check if the scoring worked correctly, especially when the player keeps guessing wrong and eventually runs out of attempts. The first version of the tests Copilot generated did not work because it assumed check_guess() returned a simple string, but the function actually returns a tuple. This caused assertion errors when I ran pytest. After noticing this, I asked Copilot to update the tests to check result[0], and once that was fixed, the tests passed and helped confirm that the scoring logic was working properly

---

## 4. What did you learn about Streamlit and state?

- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?
In Streamlit, the whole script runs again from the top whenever the user interacts with the app, like clicking a button or entering a guess. This is called a rerun, and it means the app refreshes its logic each time something happens. Because of this, normal variables would reset every time the script reruns. To avoid losing important values, Streamlit provides session state, which stores data that should stay the same across reruns. In this game, things like the secret number, score, and number of attempts are stored in st.session_state so the game can continue properly even though the script keeps rerunning.

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
- This could be a testing habit, a prompting strategy, or a way you used Git.
One habit I want to reuse in future projects is writing tests to verify my fixes instead of relying only on manual testing. In this project, I used pytest to check whether the scoring logic worked correctly after multiple guesses. This helped me confirm that the logic behaved as expected and made debugging easier. 

- What is one thing you would do differently next time you work with AI on a coding task?
One thing I would do differently next time is review the AI-generated code and tests more carefully before assuming they are correct. In this project, some of the tests Copilot generated had incorrect assumptions, which caused errors when I ran pytest.

- In one or two sentences, describe how this project changed the way you think about AI generated code.
Working with Copilot Agent for the first time showed me that AI can be very helpful for tasks like refactoring code and generating tests quickly. At the same time, I learned that its suggestions are not always fully correct, so I still need to review the code and run tests to make sure everything works as expected.
