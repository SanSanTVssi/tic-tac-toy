from game import TicTacToe


def print_board(board):
    for i in range(0, 9, 3):
        row = [cell or " " for cell in board[i:i+3]]
        print(" | ".join(row))
        if i < 6:
            print("--+---+--")

def main():
    print("=== Крестики-Нолики ===")
    player_x = "0xPLAYERX"
    player_o = "0xPLAYERO"
    board = [""] * 9
    turn = player_x
    winner = None

    while not winner:
        print("\nХодит:", "X" if turn == player_x else "O")
        print_board(board)

        try:
            index = int(input("Выбери клетку (0-8): "))
        except ValueError:
            print("Нужно ввести число от 0 до 8.")
            continue

        state = {
            "board": board,
            "turn": turn,
            "winner": winner,
            "player_x": player_x,
            "player_o": player_o,
            "user_id": turn
        }

        game = TicTacToe(state)
        if not game.move(index):
            print("❌ Ошибка:", game.get_error())
            continue

        updated = game.get_state()
        board = updated["board"]
        turn = updated["turn"]
        winner = updated["winner"]

    print_board(board)
    if winner == "draw":
        print("\nНичья 🤝")
    else:
        print(f"\nПобеда! 🎉 { 'X' if winner == player_x else 'O' }")

if __name__ == "__main__":
    main()
