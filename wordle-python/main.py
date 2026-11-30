#!/usr/bin/env python3
"""
main.py
CLI Game Runner inspired by ShhRey/Wordle-In-Python.
Runs an interactive terminal Wordle game powered by the Wordle and LetterState classes.
"""

from __future__ import annotations

import argparse
import random
import sys
from typing import List, Optional, Set

from letter_state import LetterState
from wordle import Wordle
from wordle_logic import GameService, load_words_from_csv

# ANSI Escape Codes for Terminal Colors
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN_BG = "\033[42m\033[30m"    # Green background, black text
ORANGE_BG = "\033[43m\033[30m"   # Orange/Yellow background, black text
BLUE_BG = "\033[44m\033[37m"     # Blue background, white text
GREY_BG = "\033[100m\033[37m"    # Grey background, white text
WHITE_KEY = "\033[47m\033[30m"   # Unused key: light grey/white


def format_letter(letter_state: LetterState) -> str:
    char = letter_state.character
    status = letter_state.status
    if status == "green":
        return f"{GREEN_BG} {char} {RESET}"
    elif status == "orange":
        return f"{ORANGE_BG} {char} {RESET}"
    elif status == "blue":
        return f"{BLUE_BG} {char} {RESET}"
    else:
        return f"{GREY_BG} {char} {RESET}"


def display_board(wordle: Wordle) -> None:
    print("\n--- GAME BOARD ---")
    for r in range(wordle.MAX_ATTEMPTS):
        row_str = "| "
        for c in range(wordle.WORD_LENGTH):
            if r < len(wordle.results):
                letter_state = wordle.results[r][c]
                row_str += format_letter(letter_state) + " | "
            else:
                row_str += "   | "
        print(row_str)


def display_keyboard(wordle: Wordle) -> None:
    print("\nVirtual Keyboard (Grey < Orange < Blue < Green):")
    rows = [
        ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p'],
        ['a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l'],
        ['z', 'x', 'c', 'v', 'b', 'n', 'm']
    ]
    for row in rows:
        row_str = ""
        for key in row:
            status = wordle.keyboard_status.get(key)
            formatted = f" {key.upper()} "
            if status == "green":
                row_str += f"{GREEN_BG}{formatted}{RESET} "
            elif status == "blue":
                row_str += f"{BLUE_BG}{formatted}{RESET} "
            elif status == "orange":
                row_str += f"{ORANGE_BG}{formatted}{RESET} "
            elif status == "grey":
                row_str += f"{GREY_BG}{formatted}{RESET} "
            else:
                row_str += f"{WHITE_KEY}{formatted}{RESET} "
        print(row_str)


def prompt_difficulty(default: str = "medium") -> str:
    while True:
        try:
            choice = input(f"Select difficulty (easy/medium/hard) [{default}]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            raise
        if not choice:
            return default
        if choice in ("easy", "medium", "hard"):
            return choice
        print("❌ Invalid choice. Please enter easy, medium, or hard.")


def prompt_word_length(default: int = 5) -> int:
    while True:
        try:
            choice = input(f"Select word length (5/6/7) [{default}]: ").strip()
        except (EOFError, KeyboardInterrupt):
            raise
        if not choice:
            return default
        if choice in ("5", "6", "7"):
            return int(choice)
        print("❌ Invalid choice. Please enter 5, 6, or 7.")


def play(
    words: Set[str],
    initial_difficulty: Optional[str] = None,
    initial_length: Optional[int] = None,
) -> None:
    print("==================================")
    print("       WELCOME TO WORDLE (PYTHON) ")
    print("==================================")
    print(f"Loaded dictionary with {len(words)} words (5-, 6-, and 7-letter).")

    service = GameService()
    total_score = 0
    streak = 0

    play_again = True
    while play_again:
        try:
            difficulty = initial_difficulty or prompt_difficulty("medium")
            word_length = initial_length or prompt_word_length(5)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting. Thanks for playing!")
            return

        # Clear CLI overrides after the first round so subsequent rounds can be re-selected
        initial_difficulty = None
        initial_length = None

        word_list = sorted(w for w in service.dictionary if len(w) == word_length)
        if not word_list:
            print(f"❌ No {word_length}-letter words found in dictionary.")
            return

        secret = random.choice(word_list)
        game = Wordle(secret, difficulty=difficulty, word_length=word_length)
        print(f"\nStarting {difficulty.upper()} mode ({game.WORD_LENGTH}-letter word, {game.MAX_ATTEMPTS} attempts, {game.MAX_HINTS} hints).")
        print(f"Score: {total_score} | Streak: {streak}")
        print(f"Commands: Enter a {game.WORD_LENGTH}-letter word, or type 'HINT', 'ADD <word>', or 'RESET'.")

        while game.can_attempt:
            display_board(game)
            display_keyboard(game)

            attempt_num = len(game.attempts) + 1
            try:
                user_input = input(f"\nGuess #{attempt_num}/{game.MAX_ATTEMPTS} (or HINT/ADD/RESET): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nExiting. Thanks for playing!")
                return

            if user_input == "reset":
                print("🔄 Resetting game...")
                break

            if user_input == "add" or user_input.startswith("add "):
                new_word = user_input[3:].strip()
                if not new_word:
                    try:
                        new_word = input("Enter a 5-, 6-, or 7-letter word to add: ").strip()
                    except (EOFError, KeyboardInterrupt):
                        print("\nExiting. Thanks for playing!")
                        return
                try:
                    res = service.add_word(new_word)
                    words.add(res["word"])
                    print(f"✅ {res['message']}")
                except ValueError as e:
                    print(f"❌ {e}")
                continue

            if user_input == "hint":
                hint_info = game.use_hint()
                if hint_info is None:
                    if game.hints_left <= 0:
                        print("❌ No hints remaining!")
                    else:
                        print("✨ All secret letters have already been revealed or hinted!")
                    continue

                target_letter, played_wrong = hint_info
                print(f"💡 Hint used! {game.hints_left} hints remaining.")
                print(f"🔵 Letter '{target_letter.upper()}' highlighted in BLUE on keyboard.")
                if played_wrong:
                    print(f"👉 Since '{target_letter.upper()}' was played in the wrong location before, it is suggested for your next guess!")
                continue

            if len(user_input) != game.WORD_LENGTH:
                print(f"❌ Error: Guess must be exactly {game.WORD_LENGTH} letters.")
                continue

            if not user_input.isalpha():
                print("❌ Error: Guess must contain only alphabetic characters.")
                continue

            if user_input not in service.dictionary:
                print("❌ Error: Not in official word list.")
                continue

            game.attempt(user_input)

        display_board(game)
        if game.is_solved:
            round_score = game.calculate_score()
            total_score += round_score
            streak += 1
            print(f"🎉 GENIUS! You guessed the word correctly! (+{round_score} pts | Total: {total_score} | Streak: {streak})")
        elif game.remaining_attempts <= 0:
            streak = 0
            print(f"😢 Game Over! The secret word was: {game.secret.upper()} (Total Score: {total_score} | Streak reset to 0)")

        try:
            resp = input("\nWould you like to play a New Game? (y/n): ").strip().lower()
            if not resp.startswith("y"):
                play_again = False
                print("Thanks for playing!")
        except (EOFError, KeyboardInterrupt):
            print("\nThanks for playing!")
            play_again = False


def main() -> None:
    parser = argparse.ArgumentParser(description="Wordle in Python (ShhRey style)")
    parser.add_argument("--csv", type=str, default=None, help="Custom CSV dictionary path")
    parser.add_argument("-d", "--difficulty", choices=["easy", "medium", "hard"], default=None, help="Difficulty level")
    parser.add_argument("-l", "--length", type=int, choices=[5, 6, 7], default=None, help="Word length (5, 6, or 7)")
    args = parser.parse_args()
    words = load_words_from_csv(args.csv)
    play(words, initial_difficulty=args.difficulty, initial_length=args.length)


if __name__ == "__main__":
    main()
