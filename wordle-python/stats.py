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

def create_stats():
    """Create statistics for a new player."""
    return {
        "games_played": 0,
        "games_won": 0,
        "games_lost": 0,
        "guess_distribution": {}
    }

def update_stats(stats, won, guesses_used=None):
    """Update player statistics after a completed game."""
    stats["games_played"] += 1

    if won:
        stats["games_won"] += 1

        if guesses_used is not None:
            guess_key = str(guesses_used)
            distribution = stats["guess_distribution"]

            distribution[guess_key] = (
                distribution.get(guess_key, 0) + 1
            )

    else:
        stats["games_lost"] += 1

def get_win_percentage(stats):
    """Calculate the player's win percentage."""
    if stats["games_played"] == 0:
        return 0.0

    percentage = (
        stats["games_won"] / stats["games_played"]
    ) * 100

    return round(percentage, 1)
