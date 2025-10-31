# [File: hangman_game/main.py]
# This is the main entry point for the Hangman game.
# It controls the top-level game flow.

from game.engine import GameEngine
from ui import display

def main():
    """
    Main function to run the Hangman game.
    """
    display.display_welcome()
    engine = GameEngine()
    
    # Show stats from previous sessions on start
    if engine.stats['games_played'] > 0:
        print("Welcome back! Here are your stats so far:")
        display.display_stats(engine.stats)
    
    play = True
    while play:
        engine.run_game_round()
        play = display.ask_play_again()
        
    print("\nThanks for playing Hangman! Goodbye.")

if __name__ == "__main__":
    main()