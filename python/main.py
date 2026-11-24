from board import Board

def main():
    """
    Main function; sets up the game and handles turns until a player wins
    """
    option = ""

    # Determine who goes first
    while option not in ("y", "n"):
        option = input("Would you like to go first? (y/n): ")
        print()

    is_player_first = option == "y"

    time_limit = int(input("How long should the computer think about its move (in seconds)? : "))
    print()

    board = Board()
    board.print_board()

    # Handle the player's first move if they go first
    if is_player_first:
        while True:
            move = input("Choose your next move: ")
            print()

            if board.move("O", move):
                break
                
                print("Invalid move")

        board.print_board()

    winner = " "
    iteration = 5

    # Alternate turns until a winner is found
    while winner == " ":
        # Computer move (hardcoded temp)
        bot_move = f"A{iteration}"
        board.move("X", bot_move)

        board.print_board()

        winner = board.check_for_winner()

        if winner == "X":
            break

        # Player move
        while True:
            move = input("Choose your next move: ")
            print()

            if board.move("O", move):
                break

            print("Invalid move")

        board.print_board()

        winner = board.check_for_winner()

        if winner == "O":
            break

        iteration -= 1

    # Display the result of the game
    if winner == "O":
        print("You win!")
    else:
        print("You lost!")

    print("Game Over!")


if __name__ == '__main__':
    main()