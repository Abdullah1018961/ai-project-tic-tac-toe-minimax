"""Checks for the node counter, the evidence log and the images."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import engine
from engine import AI, HUMAN, apply_move, best_ai_move, new_board
from evidence import OUTPUT, build_evidence
from figures import MID_GAME, ai_choice_figure, node_figure
from node_count import full_tree, move_scores, play_every_game


class TestNodeCount(unittest.TestCase):
    def test_counter_matches_the_real_engine(self):
        # Count the real calls to engine.minimax and compare with the counter.
        for opening in range(9):
            board = apply_move(new_board(), opening, HUMAN)
            with mock.patch.object(engine, "minimax", wraps=engine.minimax) as spy:
                best_ai_move(board)
            self.assertEqual(spy.call_count, move_scores(board)[1])

    def test_pruning_does_not_change_any_score(self):
        for opening in range(9):
            board = apply_move(new_board(), opening, HUMAN)
            self.assertEqual(move_scores(board, True)[0], move_scores(board, False)[0])

    def test_numbers_in_readme(self):
        self.assertEqual(full_tree(prune=False), 549946)
        self.assertEqual(full_tree(prune=True), 20866)
        self.assertEqual(play_every_game(), {HUMAN: 0, AI: 368, "Draw": 153})

    def test_ai_avoids_the_corner_trap(self):
        # With X on two opposite corners, an empty corner loses and an edge draws.
        scores, _ = move_scores(MID_GAME)
        self.assertEqual([p for p, score in scores.items() if score < 0], [2, 6])
        self.assertEqual(best_ai_move(MID_GAME), 1)

    def test_faster_win_scores_higher(self):
        board = ["O", "O", "", "X", "X", "", "", "", ""]
        scores, _ = move_scores(board)
        self.assertEqual(scores[2], 9)
        self.assertEqual(max(scores.values()), 9)


class TestOutputs(unittest.TestCase):
    def test_evidence_matches_the_submitted_log(self):
        self.assertEqual(build_evidence(), OUTPUT.read_text(encoding="utf-8"))

    def test_figures_are_created(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertGreater(ai_choice_figure(Path(folder)).stat().st_size, 0)
            self.assertGreater(node_figure(Path(folder)).stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
