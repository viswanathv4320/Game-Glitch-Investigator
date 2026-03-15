# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it?
- List at least two concrete bugs you noticed at the start  
  (for example: "the hints were backwards").
The hints were reversed. So when the secret number is actually higher, it says "Go Lower" instead of "Go Higher"
"New Game" button doesn't work the way it should. All the setting should reset and be ready for a new game, but instead only the Hint and Text is being cleared. It is currently only generating a new Secret number, but it is not clearing the history.
When  "Hard" Difficulty level is selected, the main window text doesn't change. It says Range of numbers if from 1 to 50 on the left, but in the main screen it still says select a number from 1 to 100. 
Number of Attempts also seem inconsistent for all difficulty levels.
Hard range should be 1 to 100, normal range should be 1 to 50.



Need 
---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
Copilot 

- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
*Example*
Prompt - Refactor update_score function to logic_utils.py from app.py, fixing the bug that is mentioned. Update app.py to call the function from logic_utils.py. There's another thing that should be added. If all the attempts are over, and user hasn't guessed the secret number, from the number of attempts that is defined for the difficulty level, the user gets 0 points.
AI suggestion - The agent refactored the update_score function into logic_utils.py and resolved the mentioned bug. It also corrected variable references throughout app.py. For example, the number range prompt was updated from the hardcoded "guess the number between 0 and 100" to the dynamic {low} and {high} variables, properly reflecting the different ranges across difficulty levels. Furthermore, it introduced an attempt_limit variable tied to the selected difficulty level, which was passed into update_score so that scores are calculated relative to the number of allowed attempts. If a player uses all their attempts without guessing correctly, they are awarded 0 points.
pytest script has been written to test this bug and streamlit application is also manually tested.

- Give one example of an AI suggestion that was incorrect or misleading (including what the AI suggested and how you verified the result).
*Example*
Asked to generate pytest case for the above fix that it has done. 
Prompt - generate a pytest case in test/test_game_logic.py to test the fix that you have made.
AI suggestion - The AI created the test script, however when running pytest it resulted in assertion errors. After inspecting logic_utils.py, the check_guess function was returning a tuple (e.g. ('Win', '🎉 Correct!')), but the generated test was asserting against a plain string like "Win". The fix was to update the assertions to check result[0] instead. 	

Sent this prompt again to fix the issue - The pytest tests are failing with assertion errors because check_guess returns a tuple, but the tests are comparing against a plain string. Update the assertions in test_game_logic.py to check result[0] instead. 
AI has fixed the issue and all the four tests has passed when pytest is executed. 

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
