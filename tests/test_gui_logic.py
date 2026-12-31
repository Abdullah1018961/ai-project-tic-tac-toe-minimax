"""Game flow of the window. Tkinter is replaced by a mock, so no display is needed."""
import importlib
import sys
import unittest
from unittest import mock


class FakeVar:
    """Stands in for tk.StringVar."""

    def __init__(self, value=""):
        self.value = value

    def set(self, value):
        self.value = value


class TestGameFlow(unittest.TestCase):
    def setUp(self):
        fake_tk = mock.MagicMock()
        fake_tk.StringVar = FakeVar
        with mock.patch.dict(sys.modules, {"tkinter": fake_tk}):
            sys.modules.pop("main", None)
            main = importlib.import_module("main")
            self.window = mock.MagicMock()
            self.app = main.TicTacToeApp(self.window)
        sys.modules.pop("main", None)

    def run_ai(self):
        """Run the AI move that the window scheduled with after()."""
        self.window.after.call_args.args[1]()

    def test_ai_answers_a_human_move(self):
        self.app.human_move(0)
        self.assertEqual(self.app.status.value, "AI is thinking...")
        self.run_ai()
        self.assertEqual(self.app.board, ["X", "", "", "", "O", "", "", "", ""])
        self.assertEqual(self.app.status.value, "Your turn: X")

    def test_clicks_are_ignored_while_ai_is_thinking(self):
        self.app.human_move(0)
        self.app.human_move(1)
        self.assertEqual(self.app.board.count("X"), 1)

    def test_click_on_a_used_cell_is_ignored(self):
        self.app.human_move(0)
        self.run_ai()
        before = self.app.board
        self.app.human_move(4)
        self.assertEqual(self.app.board, before)

    def test_new_game_cancels_a_waiting_ai_move(self):
        self.app.human_move(0)
        self.app.reset()
        self.run_ai()
        self.assertEqual(self.app.board, [""] * 9)

    def test_ai_win_is_scored_once_and_survives_new_game(self):
        for cell in (0, 1, 3):
            self.app.human_move(cell)
            self.run_ai()
        self.assertEqual(self.app.status.value, "AI wins!")
        self.app.human_move(8)
        self.app.reset()
        self.assertEqual(self.app.scores, {"Human": 0, "AI": 1, "Draw": 0})


if __name__ == "__main__":
    unittest.main()
