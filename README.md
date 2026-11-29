# Number Game 🎮

A simple Python console game. The player enters a range, and the program counts from 1 up to that number, replacing some numbers with words.

## How it works

- Type `start` to begin the game
- Enter a number (the range you want)
- The program prints each number from 1 to your number, with these rules:
  - Divisible by 3 and 5 → `TinPach`
  - Divisible by 3 → `Tin`
  - Divisible by 5 → `Pach`
  - Otherwise → the number itself

## Example (range = 15)

```
1
2
Tin
4
Pach
Tin
7
8
Tin
Pach
11
Tin
13
14
TinPach
```

## How to run

1. Install [Python 3](https://www.python.org/downloads/)
2. Clone this repository:
   ```
   git clone https://github.com/Hafizur974/number-game.git
   ```
3. Go into the folder and run:
   ```
   cd number-game
   python main.py
   ```

## What I learned

- `input()` and `int()` for user input
- `for` loops and `range()`
- `if / elif / else` conditions
- The `%` (remainder) operator

## Author

[@Hafizur974](https://github.com/Hafizur974)
