HUMAN, AI = "X", "O"
WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
             (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def show(board):
    """Print the board. Empty cells show their position number."""
    cells = [mark if mark != " " else str(i + 1) for i, mark in enumerate(board)]
    print()
    for row in range(0, 9, 3):
        print(" " + " | ".join(cells[row:row + 3]))
        if row < 6:
            print("---+---+---")
    print()


def legal_moves(board):
    return [i for i, mark in enumerate(board) if mark == " "]


def winner(board):
    """Return 'X', 'O', 'Draw', or None if the game is still going."""
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None if legal_moves(board) else "Draw"


def minimax(board, ai_turn):
    """Score a position: positive means the computer is winning."""
    result = winner(board)
    empty = len(legal_moves(board))
    if result == AI:
        return 1 + empty       # prefer faster wins
    if result == HUMAN:
        return -1 - empty      # prefer slower losses
    if result == "Draw":
        return 0

    scores = []
    for move in legal_moves(board):
        board[move] = AI if ai_turn else HUMAN
        scores.append(minimax(board, not ai_turn))
        board[move] = " "
    return max(scores) if ai_turn else min(scores)


def best_move(board):
    def score(move):
        board[move] = AI
        value = minimax(board, False)
        board[move] = " "
        return value

    return max(legal_moves(board), key=score)


def human_move(board):
    while True:
        choice = input("Your move (1-9): ").strip()
        if choice in [str(m + 1) for m in legal_moves(board)]:
            return int(choice) - 1
        print("Invalid move. Pick an empty number.")


def main():
    board = [" "] * 9
    print("You are X, the computer is O.")
    turn = HUMAN

    while winner(board) is None:
        if turn == HUMAN:
            show(board)
            board[human_move(board)] = HUMAN
            turn = AI
        else:
            move = best_move(board)
            board[move] = AI
            print("Computer chose", move + 1)
            turn = HUMAN

    show(board)
    result = winner(board)
    if result == HUMAN:
        print("You win!")
    elif result == AI:
        print("You lose. The computer wins!")
    else:
        print("It's a draw!")


if __name__ == "__main__":
    main()
  
