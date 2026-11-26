"""
Automated tests for player results and statistics.
"""

import unittest

from stats import (
    create_stats,
    get_encouragement,
    get_num_guesses,
    get_win_percentage,
    update_stats,
)
from wordle import Wordle

class TestStats(unittest.TestCase):

    def test_new_stats_start_at_zero(self):
        """A new player should start with no game history."""

        stats = create_stats()

        self.assertEqual(stats["games_played"], 0)
        self.assertEqual(stats["games_won"], 0)
        self.assertEqual(stats["games_lost"], 0)
        self.assertEqual(stats["guess_distribution"], {})

    def test_win_updates_stats(self):
        """A win increases games played and games won."""
        stats = create_stats()

        # Simulate winning a game in 3 guesses.
        update_stats(stats, True, 3)

        self.assertEqual(stats["games_played"], 1)
        self.assertEqual(stats["games_won"], 1)
        self.assertEqual(stats["games_lost"], 0)
        self.assertEqual(stats["guess_distribution"] ["3"], 1)

    def test_loss_updates_stats(self):
        """A loss should be recorded without changing guess distribution."""

        stats = create_stats()

        # A lost game has no successful guess count.
        update_stats(stats, False)

        self.assertEqual(stats["games_played"], 1)
        self.assertEqual(stats["games_won"], 0)
        self.assertEqual(stats["games_lost"], 1)
        self.assertEqual(stats["guess_distribution"], {})

    def test_multiple_games_update_totals(self):
        """Stats should stay accurate accross several games."""

        stats = create_stats()

        update_stats(stats, True, 2)
        update_stats(stats, False)
        update_stats(stats, True, 5)
        update_stats(stats, False)

        self.assertEqual(stats["games_played"], 4)
        self.assertEqual(stats["games_won"], 2)
        self.assertEqual(stats["games_lost"], 2)

    def test_different_guess_counts(self):
        """Different winning guess counts should be tracked separately."""

        stats = create_stats()

        update_stats(stats, True, 1)
        update_stats(stats, True, 3)
        update_stats(stats, True, 5)
        update_stats(stats, True, 5)

        self.assertEqual(stats["guess_distribution"] ["1"], 1)
        self.assertEqual(stats["guess_distribution"] ["3"], 1)
        self.assertEqual(stats["guess_distribution"] ["5"], 2)

    def test_loss_does_not_change_guess_distribution(self):
        """Losing should not create an entry in guess distribution."""

        stats = create_stats()

        update_stats(stats, True, 4)
        update_stats(stats, False)

        self.assertEqual(stats["guess_distribution"], {"4": 1})

    def test_zero_percent_win_rate(self):
        """A player with only losses should have a 0 percent win rate."""

        stats = create_stats()

        update_stats(stats, False)
        update_stats(stats, False)

        self.assertEqual(get_win_percentage(stats), 0.0)

    def test_half_win_rate(self):
        """One win in two games should produce a 50% win rate."""

        stats = create_stats()

        update_stats(stats, True, 4)
        update_stats(stats, False)

        self.assertEqual(get_win_percentage(stats), 50.0)

    def test_seventy_five_percent_win_rate(self):
        """Three wins in four games should produce a 75% win rate."""

        stats = create_stats()

        update_stats(stats, True, 3)
        update_stats(stats, True, 4)
        update_stats(stats, True, 5)
        update_stats(stats, False)

        self.assertEqual(get_win_percentage(stats), 75.0)

    def test_perfect_win_rate(self):
        """A player who wins every game should have a 100% win rate."""

        stats = create_stats()

        update_stats(stats, True, 2)
        update_stats(stats, True, 5)

        self.assertEqual(get_win_percentage(stats), 100.0)

    def test_encouragement_messages(self):
        """Different guess counts should return different messages."""

        self.assertEqual(get_encouragement(1), "Genius! First try!")

        self.assertEqual(get_encouragement(3), "Nice work!")

        self.assertEqual(get_encouragement(6), "You did it!")

        self.assertEqual(get_encouragement(7), "Great job sticking with it!")

    def test_number_of_guesses(self):
        """Guess count should match the number of submitted attempts."""

        # Simulation game.
        game = Wordle("JOLLY")

        # A brand-new game has no guesses.
        self.assertEqual(get_num_guesses(game), 0)

        game.attempt("TABLE")
        self.assertEqual(get_num_guesses(game), 1)

        game.attempt("POUND")
        self.assertEqual(get_num_guesses(game), 2)

        game.attempt("JOLLY")
        self.assertEqual(get_num_guesses(game), 3)

if __name__ == "__main__":
    unittest.main()

