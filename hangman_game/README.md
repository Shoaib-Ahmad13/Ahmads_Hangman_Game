# Advanced Programming in Python Course
# Hangman Game Project

A terminal-based Hangman game built in Python, as of the assignment requirements.

## How to Run the Game

1.  Please make sure that Python 3 installed.
2.  Clone or download this repository.
3.  Open your terminal and open to the `hangman_game/` directory.
4.  Run the game using the following command:

    ```bash
    python main.py
    ```

    *The game must be run from the `hangman_game/` directory, not from within a sub-folder.*

## Project Features

### Wordlist Format and Categories

* **Main Wordlist:** The primary wordlist is located at `words/words.txt`. This list is used when the player selects the "All Words" category or presses Enter at the category selection.
* **Categories:** Category-specific wordlists are stored as `.txt` files in the `categories/` directory (e.g., `categories/Animals.txt`). The game automatically detects any `.txt` file in this folder and lists it as a playable category.
* All wordlist files must have one word per line.

### Scoring Method

* **Win:** A winning game earns points based on the formula:
    `(word_length * 10) - (wrong_guesses * 5)`
* **Loss:** A losing game always scores 0 points for the round.
* **Persistent Stats:** Total score, games played, wins, losses, win rate, and average score are tracked across all sessions and saved in `stats.json`.

### How Logs Are Saved

* At the end of **every** completed game (win or lose), a new log is created.
* A **new, unique folder** is created inside the `game_log/` directory (e.g., `game_log/game1/`, `game_log/game2/`, etc.).
* Inside this new folder, a `log.txt` file is written, containing:
    * A timestamp
    * The chosen category and secret word
    * A full list of all guesses and their results
    * The final result (Win/Loss) and score for the round
