# [File: hangman_game/game/wordlist.py]
# Handles loading words and categories from the file system

import random
from pathlib import Path

# Define base paths using pathlib
BASE_DIR = Path(__file__).resolve().parent.parent
WORDS_FILE = BASE_DIR / "words" / "words.txt"
CATEGORIES_DIR = BASE_DIR / "categories"

def get_categories() -> dict[str, Path]:
    """
    Scans the categories directory and returns a dictionary
    of category names and their file paths.
    """
    categories = {}
    if CATEGORIES_DIR.is_dir():
        for f in CATEGORIES_DIR.iterdir():
            if f.suffix == ".txt":
                # Use the file stem (name without .txt) as the category name
                category_name = f.stem.capitalize()
                categories[category_name] = f
    return categories

def load_words(filepath: Path) -> list[str]:
    """Loads a list of words from a given text file."""
    try:
        with open(filepath, 'r') as f:
            words = [line.strip().lower() for line in f if line.strip()]
        if not words:
            print(f"Warning: Word file {filepath} is empty.")
            return ["default"] # Fallback
        return words
    except FileNotFoundError:
        print(f"Error: Word file not found at {filepath}")
        return ["error"] # Fallback
    except Exception as e:
        print(f"Error loading words: {e}")
        return ["exception"] # Fallback

def get_word(category: str = None) -> (str, str):
    """
    Gets a random word.
    If a category is provided, loads from that category file.
    Otherwise, loads from the main words.txt file.
   
    """
    categories = get_categories()
    
    if category and category in categories:
        # Load from a specific category file
        filepath = categories[category]
        word_list = load_words(filepath)
        chosen_category = category
    else:
        # Default to the main words.txt file
        filepath = WORDS_FILE
        word_list = load_words(filepath)
        chosen_category = "All Words"
        
    # Select a random word from the chosen list
    word = random.choice(word_list)
    return word.upper(), chosen_category