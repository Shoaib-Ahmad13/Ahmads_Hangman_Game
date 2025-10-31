# [File: hangman_game/game/ascii_art.py]
# Contains all ASCII art for the hangman game

# The 7 states of the hangman, from 0 wrong guesses (empty) to 6 (full)
HANGMAN_PICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
   =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
   =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
   =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
   =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
   =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
   =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
   =========
    """
]

def get_hangman_stage(wrong_guesses: int) -> str:
    """
    Returns the ASCII art string for the current number of wrong guesses.
   
    Args:
        wrong_guesses: An integer from 0 to 6.

    Returns:
        The corresponding ASCII art as a string.
    """
    if 0 <= wrong_guesses < len(HANGMAN_PICS):
        return HANGMAN_PICS[wrong_guesses]
    return HANGMAN_PICS[-1] # Default to the last stage if out of bounds