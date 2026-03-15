# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test**
   - Move the logic into `logic_utils.py`
   - Run `pytest` in your terminal
   - Keep fixing until all tests pass

## 📝 Document Your Experience

### - Describe the game's purpose.

The goal of the game is to **guess the secret number within a limited number of attempts**.
The player selects a difficulty level before starting the game:

| Difficulty | Number Range | Attempts Allowed |
|------------|--------------|------------------|
| Easy       | 1 – 20       | 10               |
| Normal     | 1 – 50       | 7                |
| Hard       | 1 – 100      | 5                |

After each guess, the game provides a hint telling the player whether the secret number is **higher or lower** than the guessed number.

The player starts with a **score of 100**, and the score decreases by **10 points for each incorrect guess**.  
If the player guesses the correct number within the allowed attempts, they win the game.

### - Detail which bugs you found.

While testing the game, I found several issues in the AI-generated code that made the game behave incorrectly.

#### 1. Reversed Hints
The hints were incorrect. When the secret number was actually higher than the guess, the game sometimes displayed **“Go Lower”** instead of **“Go Higher”**, which misled the player.

#### 2. Difficulty Range Inconsistency
When switching difficulty levels, the number range displayed in the sidebar and the main screen did not always match. For example, selecting **Hard** sometimes still showed the **Normal** range in the main window.

#### 3. Attempt Count Issues
The number of attempts did not always match the selected difficulty level. This caused confusion because the attempts remaining did not reflect the correct limits for each difficulty.

#### 4. New Game Reset Issue
Clicking **New Game** generated a new secret number but did not properly reset all game state variables. Some values such as attempts and history were not fully cleared.

### - Explain what fixes you applied.

After identifying the bugs, I applied several fixes to improve the game logic and make the game playable.

#### 1. Corrected Hint Logic
The hint logic in the `check_guess()` function was fixed so that the game now correctly tells the player whether to guess **higher** or **lower** based on their input.

#### 2. Fixed Difficulty Range Display
The number range shown to the player is now dynamically generated using the `get_range_for_difficulty()` function. This ensures the range always matches the selected difficulty level.

#### 3. Standardized Attempt Limits
Attempt limits were defined using a dictionary for each difficulty level (`Easy`, `Normal`, `Hard`). This ensures the number of attempts is consistent throughout the game.

#### 4. Improved New Game Reset
The **New Game** button logic was updated to properly reset the game state, including the secret number, attempts, score, and guess history.

#### 5. Refactored Game Logic
Core game logic was moved out of `app.py` into a separate file called `logic_utils.py`.  
This made the code cleaner, easier to maintain, and easier to test.

#### 6. Added Tests
Pytest tests were added in `test_game_logic.py` to verify that the main game logic functions behave correctly. These tests check outcomes like winning guesses, incorrect hints, and score updates.

## 📸 Demo
### Advanced Edge-Case Testing

For this challenge, Copilot was used to identify possible edge cases that could break the game logic.  
Examples of edge cases tested include:

- Negative numbers
- Decimal values
- Very large numbers

Using the **Generate Tests** smart action, pytest test cases were created to verify that the game handles these inputs correctly.

The screenshot below shows the `pytest` command being executed and all tests passing.

![Game Screenshot](Screenshot_Pass_TestCase.png)

### 🤖 Feature Expansion via Agent Mode

For this challenge, **Copilot Agent Mode** was used to plan and implement additional features for the game.

The agent analyzed the existing codebase and helped implement:

- A **High Score Tracker** that stores the best score for each difficulty level.
- A **Guess History sidebar** that shows each attempt with the guess and result.
- Proper **session state management** so guess history updates after each attempt and resets when a new game starts.

Copilot also assisted in updating the relevant files (`app.py` and `logic_utils.py`) and helped resolve issues related to Streamlit state handling during game resets.
