"""
Player results and statistics for the Wordle game. 
"""

def get_num_guesses(game):
    """Return the number of valid guesses made in a game."""
    return len(game.attempts)

def get_encouragement(guesses_used):
    """Return an encouraging message based on guesses used."""
    if guesses_used == 1:
        return "Genius! First try!"
    elif guesses_used == 2:
        return "Amazing!"
    elif guesses_used == 3:
        return "Nice work!"
    elif guesses_used == 4:
        return "Good job!"
    elif guesses_used == 5:
        return "Great persistence!"
    elif guesses_used == 6:
        return "You did it!"
    else:
        return "You got it!"
