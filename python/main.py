from board import Board
from robot import Robot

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

    while True:
        time_limit = int(input("How long should the computer think about its move (in seconds)? : "))
        print()
        if 1<= time_limit <= 30:
            break

        print("Time limit must be between 1 and 30 seconds")
        
    robot = Robot(time_limit)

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

    # Alternate turns until a winner is found
    while winner == " ":
        bot_move = robot.make_move(board)
        if bot_move is None:
            print("The board is full.")
            winner = "D"
            break

        row, col = bot_move
        board.make_move("X", row, col)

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
        
        if board.is_full():
            winner = "D"
            break

    # Display the result of the game
    if winner == "O":
        print("You win!")
    elif winner == "X":
        print("You lost!")  
    else:
        print("Draw!")

    print("Game Over!")


if __name__ == '__main__':
    main()