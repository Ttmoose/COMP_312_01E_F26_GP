"""
Player results and statistics for the Wordle game. 
"""

def get_num_guesses(game):
    """Return the number of valid guesses made in a game."""

    # The Wordle class already stores every valid guess in attempts.

    # Invalid guesses are rejected before being added to this list.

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
    elif guesses_used == 7:
        return "Great job sticking with it!"
    else:
        return "You got it!"

def create_stats():
    """Create statistics for a new player."""

    # Every new player begins with no completed games.

    return {
        "games_played": 0,
        "games_won": 0,
        "games_lost": 0,
        "guess_distribution": {}
    }

def update_stats(stats, won, guesses_used=None):
    """Update player statistics after a completed game."""

    # Every completed game counts as a game played.

    stats["games_played"] += 1

    if won:
        stats["games_won"] += 1

        # Guess distribution only applies when the word was solved.

        # The key is stored as a string so it can later be saved to JSON.

        if guesses_used is not None:
            guess_key = str(guesses_used)
            distribution = stats["guess_distribution"]

            # Increase the total for this number of guesses.

            # If this guess count has never occurred, start it at zero.

            distribution[guess_key] = (
                distribution.get(guess_key, 0) + 1
            )

    else:
        # A loss counts as a completed game but does not affect the successful guess distribution.

        stats["games_lost"] += 1

def get_win_percentage(stats):
    """Calculate the player's win percentage."""

    # Avoid dividing by zero when the player has not completed a game.

    if stats["games_played"] == 0:
        return 0.0

    percentage = (
        stats["games_won"] / stats["games_played"]
    ) * 100

    # Keep the displayed percentage to one decimal place.

    return round(percentage, 1)
