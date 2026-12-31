# Tic-Tac-Toe with a Minimax AI

A desktop Tic-Tac-Toe game where you play X against an AI that searches the whole game with minimax and alpha-beta pruning, and never loses. This was my mid-semester lab project, a Complex Engineering Problem (CEP).

[![CI](https://github.com/Abdullah1018961/ai-project-tic-tac-toe-minimax/actions/workflows/ci.yml/badge.svg)](https://github.com/Abdullah1018961/ai-project-tic-tac-toe-minimax/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-4f46e5)
[![License: MIT](https://img.shields.io/badge/license-MIT-0f766e)](LICENSE)

![A mid-game board and the minimax score of each move](assets/ai_choice.png)

*Drawn from the game engine, not a screenshot. X holds two opposite corners. An empty corner would lose for the AI, so it plays an edge and keeps the draw.*

## Results

Measured by running `python src/node_count.py`:

| Every possible game against the AI | Games |
|---|---:|
| AI wins | 368 |
| Draws | 153 |
| Human wins | **0** |
| Total | 521 |

| Boards searched | Plain minimax | With alpha-beta | Saved |
|---|---:|---:|---:|
| Whole game from the empty board | 549,946 | 20,866 | 96.2 % |
| First AI reply, all 9 openings added up | 549,936 | 78,555 | 85.7 % |

![Boards searched for the first AI reply](assets/nodes_searched.png)

The saving is smaller in the second row because the AI scores each of its moves in a separate search, starting again with no alpha or beta value.

## How it works

```mermaid
flowchart LR
    A[Human clicks a cell] --> B[engine.py places X]
    B --> C{Game over?}
    C -- yes --> F[Show result, update score]
    C -- no --> D[Minimax scores every AI move]
    D --> E[AI places O in the best cell]
    E --> G{Game over?}
    G -- yes --> F
    G -- no --> A
```

The AI (O) is the maximizing player and the human (X) is the minimizing player. Finished games are scored like this:

| Result | Score | Why depth is used |
|---|---|---|
| AI wins | 10 - depth | A faster win scores higher |
| Human wins | depth - 10 | A loss is delayed as long as possible |
| Draw | 0 | |

Alpha-beta pruning stops a branch when `beta <= alpha`, because it can no longer change the choice. If several moves have the same score, the AI prefers the centre, then corners, then edges.

## Quick start

```bash
git clone https://github.com/Abdullah1018961/ai-project-tic-tac-toe-minimax.git
cd ai-project-tic-tac-toe-minimax

python src/main.py        # play the game
python src/evidence.py    # run the six required scenarios
python src/node_count.py  # count boards with and without pruning
```

The game needs no extra packages, only Python with Tkinter. If Tkinter is missing on Ubuntu or Debian, run `sudo apt install python3-tk`. To draw the images again:

```bash
pip install -r requirements.txt
python src/figures.py
```

## Project structure

```text
src/
  engine.py      rules, minimax, alpha-beta, best move
  main.py        Tkinter window, score and New Game button
  evidence.py    writes the six scenario logs
  node_count.py  counts the boards searched
  figures.py     draws the images in assets/
tests/           automated checks
report/          the test logs submitted with the project
```

## Tests

```bash
pip install -r requirements.txt pytest ruff
pytest -q
ruff check .
```

- `test_game.py`: the nine tests submitted with the project. One plays every possible human reply and checks that the AI never loses.
- `test_node_count.py`: checks the numbers on this page, and that pruning never changes a score.
- `test_gui_logic.py`: checks turns, blocked clicks, the score and New Game. Tkinter is replaced by a mock, so the window itself is not tested.

## Limitations

- Fixed 3x3 board, one difficulty level and local play only.
- The human always moves first.
- A full search is practical because the board is small.
- Passing alpha from one AI move to the next would prune more. This version does not do that.

---

**Abdullah Haider** · 2025(S)-CYS-69 · Section B<br>
CYS-241L Artificial Intelligence · Instructor: Hafiz Muhammad Mubashar Imran<br>
Department of Cyber Security, University of Engineering and Technology (UET), Lahore<br>
[All labs](https://github.com/Abdullah1018961/AI_ML_LAB_CYS_69)
