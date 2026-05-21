# Soot Sprite Sudoku
---

Sudoku built in Python using [pygame](https://www.pygame.org/). The game features a soot sprite theme, three difficulty levels and win/lose screens with soot sprite rewards.


## Requirements
---

| Requirement | Version |
|-------------|---------|
| Python | >= 3.x |
| pygame | Any recent version |


## Features
---

### Main Menu
---

When the game opens, the main menu appears with the title "Welcome to Soot Sprite Sudoku" displayed over a soot sprite background. Three difficulty buttons let the player choose how many cells will be removed from the solved board before play begins.

**Difficulty settings:**

| Difficulty | Cells Removed |
|------------|---------------|
| Easy | 30 |
| Medium | 40 |
| Hard | 50 |

![Main Menu](Images/main_menu.png)

### Instructions Screen
---

After selecting a difficulty, a brief instructions screen explains the two-step input system before dropping the player into the game.

![Instructions Screen](Images/instructions.png)

### The Game Board
---

The play screen shows a 9×9 Sudoku grid centered on a light blue background with a smaller soot sprite overlay. Three buttons run along the bottom of the window.

**Selecting a cell** — click any cell on the board to select it. The selected cell is highlighted with a red border. Arrow keys can also be used to move the selection.

**Sketching a number** — with a cell selected, press any number key (1–9) to sketch a candidate value. The sketch appears in the top-left corner of the cell in small gray text and does not commit the value yet.

**Placing a number** — press Enter to confirm the sketched value and write it into the board. The game immediately checks the board state:
- If any cells are still empty, play continues.
- If the board is fully filled but incorrect, the lose screen appears.
- If the board is fully filled and correct, the win screen appears.

Only empty cells (cells that were not part of the original puzzle) can be filled in.

![Game Board](Images/game.png)

### Game Buttons
---

- **Reset** — clears all player-entered values and sketches, restoring the board to the original puzzle generated at the start of the session.
- **Restart** — returns to the main menu so the player can choose a new difficulty.
- **Exit** — closes the game.


### Winning
---

When the board is fully and correctly filled, the win screen appears over the soot sprite background:

1. "You Win!" is displayed.
2. The subtitle reads "You Earned Some Star Candies!"
3. An Exit button closes the game.

![Win Screen](Images/win.png)

### Losing
---

If the player places a number that completes the board incorrectly, the lose screen appears:

1. "Game Over!" is displayed.
2. The subtitle reads "You Didn't Get Any Star Candies!"
3. A Restart button returns to the main menu.

![Lose Screen](Images/lose.png)

## Controls Reference
---

| Action | Input |
|--------|-------|
| Select a cell | Left-click |
| Move selection | Arrow keys |
| Sketch a number | Number keys 1–9 |
| Place sketched number | Enter |
| Reset board to original | Click Reset |
| Return to main menu | Click Restart |
| Quit | Click Exit or close the window |


## Running
---

```bash
python3 sudoku.py
```

Or use the provided shell script:

```bash
bash main.sh
```

Both `SudokuSootSprites.png` and `SmallerSudokuSootSprites.png` must be present in the same directory as `sudoku.py` for the game to launch.
