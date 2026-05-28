class TicTacToe:
    def __init__(self, state: dict):
        self.state = state
        self.board = state["board"]
        self.turn = state["turn"]
        self.player_x = state["player_x"]
        self.player_o = state["player_o"]
        self.user_id = state["user_id"]
        self.symbol = self._get_symbol()
        self.winner = state.get("winner", None)
        self.error = None

    def _get_symbol(self):
        if self.user_id == self.player_x:
            return "X"
        elif self.user_id == self.player_o:
            return "O"
        else:
            self.error = "Invalid user"
            return None

    def is_valid_move(self, index):
        if self.error:
            return False
        if self.winner:
            self.error = "Game over"
            return False
        if self.user_id != self.turn:
            self.error = "Not your turn"
            return False
        if not (0 <= index < 9):
            self.error = "Invalid cell index"
            return False
        if self.board[index] != "":
            self.error = "Cell occupied"
            return False
        return True

    def move(self, index):
        if not self.is_valid_move(index):
            return False

        self.board[index] = self.symbol
        self._check_winner()
        if not self.winner:
            self.turn = self.player_o if self.user_id == self.player_x else self.player_x
        return True

    def _check_winner(self):
        wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6],
        ]
        for a, b, c in wins:
            if self.board[a] == self.board[b] == self.board[c] != "":
                self.winner = self.user_id
                return
        if all(cell != "" for cell in self.board):
            self.winner = "draw"

    def get_state(self):
        return {
            "board": self.board,
            "turn": self.turn,
            "winner": self.winner
        }

    def get_error(self):
        return self.error
