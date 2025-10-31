# [File: hangman_game/game/engine.py]
# Contains the core gameplay logic, state management,
# scoring, and logging.

import json
import datetime
from pathlib import Path
from game import wordlist
from ui import display

# Define paths using pathlib
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "game_log"
STATS_FILE = BASE_DIR / "stats.json"

# Game constants
MAX_WRONG_GUESSES = 6

class GameEngine:
    """Manages the entire state and logic of a Hangman game session."""
    
    def __init__(self):
        self.stats = self._load_stats()
        self._initialize_game()

    def _initialize_game(self):
        """Resets the state for a new round."""
        self.word = ""
        self.category = ""
        self.progress = ""
        self.guessed_letters = []
        self.wrong_guesses = 0
        self.game_over = False
        self.win = False
        self.round_score = 0
        self.guess_log = [] # For logging
        self.progress_trace = [] # For logging

    def _load_stats(self) -> dict:
        """Loads persistent stats from stats.json."""
        try:
            if STATS_FILE.exists():
                with open(STATS_FILE, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Could not load stats, resetting. Error: {e}")
        
        # Default stats if file doesn't exist or is corrupt
        return {
            "games_played": 0,
            "wins": 0,
            "losses": 0,
            "total_score": 0,
            "win_rate": 0.0,
            "avg_score": 0.0
        }

    def _save_stats(self):
        """Saves persistent stats to stats.json."""
        # Update derived stats
        self.stats['games_played'] += 1
        if self.win:
            self.stats['wins'] += 1
        else:
            self.stats['losses'] += 1
        
        self.stats['total_score'] += self.round_score
        
        total_games = self.stats['games_played']
        if total_games > 0:
            self.stats['win_rate'] = (self.stats['wins'] / total_games) * 100
            self.stats['avg_score'] = self.stats['total_score'] / total_games
            
        try:
            with open(STATS_FILE, 'w') as f:
                json.dump(self.stats, f, indent=4)
        except Exception as e:
            print(f"Error saving stats: {e}")

    def _calculate_score(self) -> int:
        """
        Calculates the score for a won game.
        Losing yields 0 points.
        Formula: (word_length * 10) - (wrong_guesses * 5)
        """
        if not self.win:
            return 0
        
        score = (len(self.word) * 10) - (self.wrong_guesses * 5)
        return max(score, 0) # Score can't be negative

    def _update_progress(self):
        """Updates the progress string (e.g., 'P Y T H _ _')."""
        progress_str = ""
        for letter in self.word:
            if letter in self.guessed_letters:
                progress_str += f"{letter} "
            else:
                progress_str += "_ "
        self.progress = progress_str.strip()
        self.progress_trace.append(f"-> {self.progress}")

    def _check_win_lose(self):
        """Checks if the game has been won or lost."""
        if self.wrong_guesses >= MAX_WRONG_GUESSES:
            self.game_over = True
            self.win = False
            display.display_loss(self.word)
        
        # Check for win: no underscores left in progress
        elif "_" not in self.progress:
            self.game_over = True
            self.win = True
            self.round_score = self._calculate_score()
            display.display_win(self.word, self.round_score)

    def _handle_guess(self, guess: str):
        """Handles a single letter guess."""
        if guess in self.guessed_letters:
            display.display_message("You already guessed that letter. Try again.")
            self.guess_log.append((guess, "Repeated"))
            return

        self.guessed_letters.append(guess)
        
        if guess in self.word:
            display.display_message("Correct!")
            self.guess_log.append((guess, "Correct"))
        else:
            display.display_message("Wrong!")
            self.wrong_guesses += 1
            self.guess_log.append((guess, "Wrong"))
            
        self._update_progress()
        self._check_win_lose()

    def _handle_full_word_guess(self):
        """Handles an optional full word guess."""
        full_guess = display.get_full_word_guess()
        
        if full_guess == self.word:
            # Win condition
            self.progress = " ".join(self.word) # Reveal word
            self.game_over = True
            self.win = True
            self.round_score = self._calculate_score()
            self.guess_log.append((full_guess, "Correct (Full Guess)"))
            display.display_win(self.word, self.round_score)
        else:
            # Wrong full word guess
            display.display_message("That's not the word. 1 wrong guess added.")
            self.wrong_guesses += 1
            self.guess_log.append((full_guess, "Wrong (Full Guess)"))
            self._check_win_lose()

    def _create_log(self):
        """
        Creates a new log file in a new game_log/gameX/ directory.
       
        """
        try:
            # Ensure base log directory exists
            LOG_DIR.mkdir(parents=True, exist_ok=True)
            
            # Find the next game number
            game_num = 1
            while (LOG_DIR / f"game{game_num}").exists():
                game_num += 1
            
            game_folder = LOG_DIR / f"game{game_num}"
            game_folder.mkdir()
            log_file_path = game_folder / "log.txt"
            
            # [cite_start]Build log content [cite: 71-78]
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            wrong_guesses_list = [g for g, r in self.guess_log if r == "Wrong"]
            
            log_content = f"""Game {game_num} Log
Timestamp: {timestamp}

Category: {self.category}
Word: {self.word}
Word Length: {len(self.word)}

Guesses (in order):
"""
            for i, (guess, result) in enumerate(self.guess_log, 1):
                log_content += f"{i}. {guess} -> {result}\n"

            log_content += f"""
Wrong Guesses List: {', '.join(wrong_guesses_list)}
Wrong Guesses Count: {self.wrong_guesses}
Remaining Attempts at End: {MAX_WRONG_GUESSES - self.wrong_guesses}

Final Result: {'Win' if self.win else 'Loss'}
Score for this game: {self.round_score}

--- Progress Trace ---
"""
            log_content += "\n".join(self.progress_trace)
            
            # Write the log file
            with open(log_file_path, 'w') as f:
                f.write(log_content)
                
        except Exception as e:
            print(f"Error: Could not write log file. {e}")

    def run_game_round(self):
        """Runs a single round of Hangman."""
        self._initialize_game()
        display.clear_screen()
        
        # 1. Select category and word
        categories = wordlist.get_categories()
        chosen_cat_name = display.get_category_choice(list(categories.keys()))
        self.word, self.category = wordlist.get_word(chosen_cat_name)
        
        self._update_progress()
        display.clear_screen()
        print(f"New word selected from '{self.category}' (length {len(self.word)})")
        
        # 2. Main game loop
        while not self.game_over:
            # THIS IS THE CORRECTED LINE:
            display.display_game_state(
                self.progress,
                self.guessed_letters,
                self.wrong_guesses,
                MAX_WRONG_GUESSES
            )
            
            guess = display.get_letter_guess()
            
            display.clear_screen()
            
            if guess == 'QUIT':
                display.display_message("Quitting game. The word was " + self.word)
                self.game_over = True # End game, but don't count as win/loss
                return # Exit without saving stats or logging
            
            elif guess == 'GUESS':
                self._handle_full_word_guess()
                
            else:
                self._handle_guess(guess)
                
        # 3. Post-game
        self._create_log() # Log every completed game
        self._save_stats() # Save stats
        display.display_stats(self.stats)