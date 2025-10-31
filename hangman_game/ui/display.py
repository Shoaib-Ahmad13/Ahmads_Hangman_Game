# [File: hangman_game/ui/display.py]
# Handles all console input and output (I/O)

from game.ascii_art import get_hangman_stage

def clear_screen():
    """Clears the terminal screen."""
    # A simple way to "clear" is to print many newlines.
    # A more robust way uses os.system('cls') or os.system('clear')
    # but this is simpler and cross-platform.
    print("\n" * 50)

def display_welcome():
    """Prints the welcome message."""
    print("===================")
    print(" Welcome to Hangman!")
    print("===================")

def display_game_state(
    progress: str,
    guessed_letters: list[str],
    wrong_guesses: int,
    max_guesses: int
):
    """
    Displays the current state of the game.
   
    """
    # Display ASCII art
    print(get_hangman_stage(wrong_guesses))
    
    print(f"\nWord: {progress}")
    
    # Display remaining attempts
    remaining = max_guesses - wrong_guesses
    print(f"Remaining attempts: {remaining}")
    
    # Display guessed letters
    print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")

def get_letter_guess() -> str:
    """
    Prompts the player for a guess and validates it.
   
    Returns a cleaned, uppercase guess (or special command).
    """
    while True:
        guess = input("Enter a letter (or type 'guess' to guess full word, 'quit' to exit): ").strip().upper()
        
        if guess == 'QUIT':
            return 'QUIT'
        
        if guess == 'GUESS':
            return 'GUESS'

        if not guess.isalpha():
            print("Invalid input. Please enter a letter.")
        elif len(guess) > 1:
            print("Invalid input. Please enter only a single letter.")
        else:
            return guess # Valid single letter

def get_full_word_guess() -> str:
    """Prompts the user to guess the full word."""
    return input("What is your full word guess? ").strip().upper()

def display_message(message: str):
    """Prints a message to the player (e.S-g., "Correct!", "Wrong!")."""
    print(f"\n*** {message} ***\n")

def get_category_choice(categories: list[str]) -> str | None:
    """
    Asks the player to choose a category.
   
    """
    print("Please choose a category:")
    print("1. All Words (from main list)")
    
    cat_map = {}
    for i, cat_name in enumerate(categories, 2):
        print(f"{i}. {cat_name}")
        cat_map[str(i)] = cat_name
        
    print("\nOr just press Enter to play with 'All Words'.")
    
    while True:
        choice = input(f"Enter a number (1-{len(categories) + 1}) or name: ").strip()
        
        if not choice or choice == '1' or choice.lower() == 'all words':
            return None # Use default list
        
        if choice in cat_map:
            return cat_map[choice] # Return category name
            
        # Check if they typed the name
        for cat_name in categories:
            if choice.lower() == cat_name.lower():
                return cat_name
                
        print("Invalid choice. Please try again.")

def display_win(word: str, score: int):
    """Displays the win message and score."""
    print(f"You win! The word was: {word}")
    print(f"Points earned this round: {score}")

def display_loss(word: str):
    """Displays the lose message."""
    print(f"You lose! The word was: {word}")

def display_stats(stats: dict):
    """Displays persistent game statistics."""
    print("\n--- Game Statistics ---")
    print(f"Games played: {stats.get('games_played', 0)}")
    print(f"Wins: {stats.get('wins', 0)}")
    print(f"Losses: {stats.get('losses', 0)}")
    print(f"Total score: {stats.get('total_score', 0)}")
    print(f"Win rate: {stats.get('win_rate', 0.0):.2f}%")
    print(f"Avg. score per game: {stats.get('avg_score', 0.0):.2f}")
    print("-----------------------\n")

def ask_play_again() -> bool:
    """Asks the player if they want to play another round."""
    while True:
        choice = input("Play again? (y/n): ").strip().lower()
        if choice.startswith('y'):
            return True
        if choice.startswith('n'):
            return False
        print("Invalid input. Please enter 'y' or 'n'.")