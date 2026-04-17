import chess

board = chess.Board()

def print_board(board):
    # This prints a text representation to the console
    print(board)

while not board.is_game_over():
    print_board(board)
    print(f"\n{'White' if board.turn else 'Black'}'s move.")
    
    move_uci = input("Enter move (e.g., e2e4): ")
    try:
        move = chess.Move.from_uci(move_uci)
        if move in board.legal_moves:
            board.push(move)
        else:
            print("Invalid Move!")
    except:
        print("Please enter moves in UCI format (e.g., 'e2e4').")

print("Game Over!")
print("Result: ", board.result())