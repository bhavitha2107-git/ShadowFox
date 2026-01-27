# Hangman Game (Task 2)

## Description
This project is a simple implementation of the classic **Hangman word-guessing game** using Python.  
The player guesses one letter at a time to uncover a hidden word. The game provides **visual progress**, **hints**, and limits the number of incorrect attempts.

---

## How the Game Works
- A secret word is predefined in the program.
- A hint is displayed to help the user.
- The user guesses letters one by one.
- Correct guesses reveal letters in the word.
- Incorrect guesses reduce the number of remaining attempts.
- The game ends when:
  - The word is fully guessed (Win), or
  - All attempts are used (Lose)

---

## Features
- Visual progress using underscores (`_`)
- Hint displayed before guessing
- Attempt tracking
- Duplicate guess checking
- Win and lose conditions

---

## File Included
- `hangman.py` – Python script containing the Hangman game logic

---

## How to Run the Program
1. Open the terminal in the project folder
2. Run the following command:

```bash
python hangman.py
