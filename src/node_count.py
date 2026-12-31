"""Count the boards searched with and without alpha-beta pruning.

`search` repeats the steps of engine.minimax, with two additions: a counter and
a switch that turns pruning off. The tests check that it matches the engine.
"""
from engine import AI, EMPTY, HUMAN, apply_move, best_ai_move, legal_moves, new_board, outcome

INF = float("inf")


def search(
    board: list[str],
    ai_turn: bool,
    depth: int,
    prune: bool,
    counter: list[int],
    alpha: float = -INF,
    beta: float = INF,
) -> float:
    """Return the minimax score and add one to counter[0] for every board visited."""
    counter[0] += 1
    result = outcome(board)
    if result == AI:
        return 10 - depth
    if result == HUMAN:
        return depth - 10
    if result == "Draw":
        return 0

    best = -INF if ai_turn else INF
    for position in legal_moves(board):
        candidate = board.copy()
        candidate[position] = AI if ai_turn else HUMAN
        score = search(candidate, not ai_turn, depth + 1, prune, counter, alpha, beta)
        if ai_turn:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if prune and beta <= alpha:
            break
    return best


def full_tree(prune: bool) -> int:
    """Boards visited when the whole game is searched from the empty board, X first."""
    counter = [0]
    search(new_board(), False, 0, prune, counter)
    return counter[0]


def move_scores(board: list[str], prune: bool = True) -> tuple[dict[int, float], int]:
    """Score every AI move, as best_ai_move does. Also return the boards visited."""
    counter = [0]
    scores = {}
    for position in legal_moves(board):
        candidate = board.copy()
        candidate[position] = AI
        scores[position] = search(candidate, False, 1, prune, counter)
    return scores, counter[0]


def first_reply_counts() -> list[tuple[int, int, int]]:
    """For each X opening: (cell number, boards with pruning, boards without)."""
    rows = []
    for opening in range(9):
        board = apply_move(new_board(), opening, HUMAN)
        rows.append((opening + 1, move_scores(board, True)[1], move_scores(board, False)[1]))
    return rows


def play_every_game() -> dict[str, int]:
    """Try every possible sequence of human moves against the AI and count the results."""
    results = {HUMAN: 0, AI: 0, "Draw": 0}

    def explore(board: list[str], human_turn: bool) -> None:
        result = outcome(board)
        if result is not None:
            results[result] += 1
        elif human_turn:
            for position in legal_moves(board):
                explore(apply_move(board, position, HUMAN), False)
        else:
            explore(apply_move(board, best_ai_move(board), AI), True)

    explore([EMPTY] * 9, True)
    return results


if __name__ == "__main__":
    without, with_pruning = full_tree(False), full_tree(True)
    print("Whole game from the empty board")
    print(f"  Without pruning: {without:,} boards")
    print(f"  With alpha-beta: {with_pruning:,} boards "
          f"({(1 - with_pruning / without) * 100:.1f} % fewer)")

    print("\nFirst AI reply, for each X opening")
    print("  X cell   alpha-beta   no pruning")
    rows = first_reply_counts()
    for cell, pruned, plain in rows:
        print(f"  {cell:^6} {pruned:>12,} {plain:>12,}")
    total_pruned, total_plain = sum(r[1] for r in rows), sum(r[2] for r in rows)
    print(f"  total  {total_pruned:>12,} {total_plain:>12,}"
          f"   ({(1 - total_pruned / total_plain) * 100:.1f} % fewer)")

    games = play_every_game()
    print(f"\nEvery possible game against the AI: {sum(games.values())}")
    print(f"  AI wins: {games[AI]}, draws: {games['Draw']}, human wins: {games[HUMAN]}")
