# Testing Procedure

This document describes both the **automated test suite** and the **manual testing procedure** used to verify `wordle-python` across the browser UI, REST API, and terminal CLI.

---

## 1. Automated Tests (32 Unit & Integration Tests)

The automated suite in `wordle-python/test_wordle.py` verifies `LetterState`, `Wordle`, `GameService`, and `WordleHandler` (HTTP endpoints and static assets).

### How to Run
```bash
cd wordle-python
python3 test_wordle.py
```
**Expected Result:** All **32 tests** pass (`Ran 32 tests ... OK`).

### Automated Arithmetic Verification (Scoring System)
`test_scoring_system` in `wordle-python/test_wordle.py` verifies the scoring arithmetic:
- Formula on win:
  `max(10, round((base + remaining_attempts * 25) * difficulty_multiplier) - hints_used * 15)`
  where `base = 100 + (word_length - 5) * 30` and `difficulty_multiplier` is `1.0` (easy), `1.25` (medium), or `1.5` (hard).
- **Verified case 1:** Medium, 5-letter word solved on attempt 1 (`5` remaining, `0` hints): `round((100 + 5 * 25) * 1.25) = 281`.
- **Verified case 2:** Same case with `1` hint used: `281 - 15 = 266`.
- **Verified case 3:** Loss after 6 incorrect guesses: `0` points.

---

## 2. Manual Testing Procedure (Browser UI)

Start the server:
```bash
cd wordle-python
python3 server.py
```
Open `http://localhost:8080` in a browser.

| Step | Action | Expected Result |
| :--- | :--- | :--- |
| **1. Initial Load** | Open `http://localhost:8080`. | Board renders 6 rows x 5 columns; `Medium` and `5 Letters` are active; `ATTEMPTS LEFT` is `6`, `HINTS LEFT` is `2`, `SCORE` is `0`, `STREAK` is `0`. |
| **2. Difficulty Selection** | Click **Easy**, then click **Hard**, then **Easy** again. | `Easy` shows 8 rows and `5` hints; `Hard` shows 4 rows and `0` hints (hint button disabled). |
| **3. Word Length Selection** | Click **6 Letters**, then **7 Letters**, then **5 Letters**. | Board columns resize to 6, 7, and 5 tiles respectively; subtitle updates to match word length and try count. |
| **4. Physical Keyboard & Focus** | Click **Easy** and **5 Letters**, type a valid 5-letter word (e.g., `crane`), and press **Enter**. | Row 1 fills with green/orange/grey tiles; `ATTEMPTS LEFT` decrements to `7`; the game does **not** reset when pressing Enter. |
| **5. Hint System** | Click **✦ Use hint**. | `HINTS LEFT` decrements by 1; one unrevealed letter from the secret word turns blue on the on-screen keyboard. |
| **6. Add New Word** | In the `+ Add word` input, type `qwertz` and click **+ Add word**. | Status displays `Added 'QWERTZ' (6-letter word) to the dictionary!`; typing in the input does not type onto the Wordle board; `qwertz` is accepted as a valid 6-letter guess. |
| **7. Invalid Add Word** | Type `hi` in `+ Add word` and submit. | Status displays `Word must be 5, 6, or 7 alphabetic letters.` |
| **8. Scoring & Streak** | Solve a round. | Status displays `(+<score> pts)`; `SCORE` increases by `<score>` and `STREAK` increments by 1 (persisted across page refresh). |

---

## 3. Manual Testing Procedure (Terminal CLI)

Start the CLI:
```bash
cd wordle-python
python3 wordle_cli.py
```

| Step | Action | Expected Result |
| :--- | :--- | :--- |
| **1. Mode Selection** | Enter `easy` at the difficulty prompt and `7` at the word length prompt. | CLI starts `EASY mode (7-letter word, 8 attempts, 5 hints)` and prints an 8x7 grid. |
| **2. Add Word in CLI** | Type `ADD planet` and press **Enter**. | Prints confirmation that `PLANET` is already in or added to the dictionary without consuming an attempt. |
| **3. Hint & Reset** | Type `HINT`, then type `RESET`. | `HINT` highlights a letter in blue and decrements hints; `RESET` starts a new round and prompts for difficulty/length again. |
| **4. CLI Flags** | Run `python3 wordle_cli.py --difficulty hard --length 6`. | Skips initial prompts and starts directly in `HARD mode (6-letter word, 4 attempts, 0 hints)`. |
