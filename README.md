# COMP 312 — Wordle Python (Web & CLI)

- **Repository:** <https://github.com/Ttmoose/COMP_312_01E_F26_GP>
- **Code of Conduct:** [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- **Testing Procedure:** [TESTING.md](TESTING.md)
- **Setup & Run Guide:** [HELP.md](HELP.md) and [wordle-python/README.md](wordle-python/README.md)

---

## Mission Statement

Our mission is to build an accessible, zero-dependency Wordle application in Python that works seamlessly in both a terminal and a web browser, while giving players flexible difficulty levels, multiple word lengths, custom vocabulary expansion, and persistent player statistics.

---

## Overview of Changes (Built on a Pre-Existing Project)

This project builds on the architecture of **[ShhRey/Wordle-In-Python](https://github.com/ShhRey/Wordle-In-Python)** (CLI `Wordle` and `LetterState` engine).

### Completed Changes
1. **Zero-Dependency Web Server & UI (`wordle-python/server.py`, `wordle-python/wordle_logic.py`, `wordle-python/static/`)**:
   - Added a multithreaded Python standard-library HTTP server with REST endpoints (`/api/games`, `/api/games/{id}/guesses`, `/api/games/{id}/hint`, `/api/games/{id}/reset`, `/api/words`).
   - Built a responsive dark-mode browser interface with on-screen and physical keyboard support.
2. **Difficulty Levels (`wordle-python/wordle.py`)**:
   - Added `easy` (8 attempts, 5 hints), `medium` (6 attempts, 2 hints), and `hard` (4 attempts, 0 hints) modes.
3. **5-, 6-, and 7-Letter Word Selection**:
   - Integrated `5-letter-word.csv`, `6-letter-word.csv`, and `7-letter-word.csv` dictionaries.
   - Added word-length selection controls to both the browser UI and the terminal CLI (`main.py` prompts and `--difficulty` / `--length` flags).
   - Fixed a browser bug where pressing `Enter` after clicking a difficulty/length button re-triggered the focused button and reset the game.
4. **Custom Word Creation (`POST /api/words` & CLI `ADD`)**:
   - Added validation and persistence so players can introduce new 5-, 6-, or 7-letter words into the dictionary and CSV files.
5. **Player Statistics & Persistent Results (`wordle-python/stats.py`)**:
   - Added tracking for games played, wins, losses, win percentage, and successful guess distribution.
   - Added post-game encouragement messages based on the number of valid guesses used.
   - Added persistent statistics using JSON so player results can be saved and restored between sessions.
   - Added safe handling for missing or corrupted statistics files.
   - Added 15 automated tests covering player statistics, guess counts, win percentages, guess distribution, and persistence.

### Unfinished / Contemplated Changes
- **Java / Spring Boot Backend (`wordle-web`)**: We initially built and tested a parallel Java 17 / Spring Boot implementation (and briefly prototyped a Java-to-Python subprocess bridge), then removed `wordle-web` to keep the repository focused on the zero-dependency Python implementation.
- **Contemplated Future Enhancements**:
  - User-selectable "Daily Word" mode seeded by date.
  - Keyboard shortcut hints and shareable emoji result grids.


## Team Contributions

- **Tuker Moose (`Ttmoose`)**: Initial web architecture, `wordle-python` HTTP server (`server.py`), session service (`wordle_logic.py`), `LetterState` / `Wordle` engine refactoring, and browser UI (`index.html`, `style.css`, `app.js`).
- **Marwa Rasouly (`mrasouly`)**: Implemented `easy`, `medium`, and `hard` difficulty levels and corresponding unit tests.
- **Malaina Pope (`mpope2205`)**: Implemented player results and persistent statistics (`stats.py`), including guess counts, encouragement messages, games played/won/lost, win percentage, guess distribution, JSON persistence, and automated statistics tests.

---

## Quick Start

```bash
# Run in browser (http://localhost:8080)
cd wordle-python
python3 server.py

# Or run in terminal
cd wordle-python
python3 wordle_cli.py

# Run automated tests
cd wordle-python
python3 test_wordle.py
python3 test_stats.py
```
