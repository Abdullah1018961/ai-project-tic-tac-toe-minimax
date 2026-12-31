"""Write the output logs of the six Complex Engineering Problem (CEP) scenarios."""
from pathlib import Path

from engine import AI, HUMAN, apply_move, best_ai_move, board_text, legal_moves, new_board, outcome

OUTPUT = Path(__file__).resolve().parent.parent / "report" / "test_evidence.txt"


def record(lines: list[str], title: str, board: list[str], passed: bool, observation: str) -> None:
    """Add one scenario: title, board, and PASS or FAIL with what was observed."""
    status = "PASS" if passed else "FAIL"
    lines.append(f"{title}\n{board_text(board)}\n{status}: {observation}\n")


def build_evidence() -> str:
    """Run the six scenarios and return the log as text."""
    lines: list[str] = []

    b = new_board()
    empty = len(legal_moves(b))
    record(lines, "1. EMPTY BOARD", b, empty == 9, f"{empty} empty cells")

    b = apply_move(b, 0, HUMAN)
    try:
        apply_move(b, 0, AI)
        record(lines, "2. OCCUPIED CELL", b, False, "occupied move accepted")
    except ValueError as ex:
        record(lines, "2. OCCUPIED CELL", b, True, f"rejected ({ex})")

    b = ["X", "X", "X", "O", "O", "", "", "", ""]
    record(lines, "3. THREE IN A ROW", b, outcome(b) == HUMAN and legal_moves(b) == [],
           f"winner = {outcome(b)}; further moves = {legal_moves(b)}")

    b = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    record(lines, "4. DRAW", b, outcome(b) == "Draw", f"outcome = {outcome(b)}")

    for title, b in (
        ("5. AI IMMEDIATE WIN", ["O", "O", "", "X", "X", "", "", "", ""]),
        ("6. AI BLOCKS THREAT", ["X", "X", "", "O", "", "", "", "", ""]),
    ):
        move = best_ai_move(b)
        cell = move + 1 if move is not None else "none"
        record(lines, title, b, move == 2, f"AI selects cell {cell}")

    return "\n".join(lines)


if __name__ == "__main__":
    text = build_evidence()
    OUTPUT.write_text(text, encoding="utf-8")
    print(text)
