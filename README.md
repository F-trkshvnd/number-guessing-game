
# Exercise 3: Number Guessing Game

## Description

This Python program is a number guessing game.

The computer generates a random number, and the user
tries to guess it.

At the beginning of each game, the user can select
one of three difficulty levels:

### Difficulty Levels

| Level | Number Range | Attempts |
|---|---|---|
| Easy | 1 - 20 | 7 |
| Medium | 1 - 50 | 6 |
| Hard | 1 - 100 | 5 |

After each incorrect guess, the program tells the user
whether the correct number is higher or lower.

The remaining attempts are also displayed.

When the user guesses correctly or runs out of attempts,
the game ends and displays the result.

The user can also choose to start a new game.

## Requirements

- Python 3.x
- No external libraries required.

## How to Run

Open a terminal and navigate to the project directory.

Run:

```bash
python main.py
```

On Linux or macOS:

```bash
python3 main.py
```

## How It Works

1. The program displays the difficulty menu.
2. The user selects a difficulty level.
3. The computer generates a random number.
4. The user enters a guess.
5. The program compares the guess with the random number.
6. If the guess is incorrect, the remaining attempts decrease.
7. The game ends when the user wins or runs out of attempts.
8. The user can choose to play again.

## Libraries Used

- `random`: Generates a random number.

## Project Structure

```text
Exercise_3_Number_Guessing/
├── main.py
├── README.md
└── .gitignore
```
