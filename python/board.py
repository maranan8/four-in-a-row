class Board:
    def __init__(self):
        """
        Initialize an empty 8x8 board
        """
        self.grid_ = [["-"] * 8 for _ in range(8)]

    def print_board(self):
        """
        Print the board with each rows' corresponding letters and each columns' corresponding
        numbers
        """
        print("  1 2 3 4 5 6 7 8")
        
        for row, cells in zip("ABCDEFGH", self.grid_):
            print(row, " ".join(cells))

        print()

    @staticmethod
    def parse_move(move):
        """
        Convert a move into row and column indicies
        """
        if len(move) != 2:
            return -1, -1

        row, col = move.upper()

        if row not in "ABCDEFGH" or col not in "12345678":
            return -1, -1

        return "ABCDEFGH".index(row), int(col) - 1

    def move(self, player, move):
        """
        Place a player's piece on the board if the move is valid
        """
        row, col = self.parse_move(move)

        # Check if coordinates are within the bounds
        if not (0 <= row < 8 and 0 <= col < 8):
            return False

        # Check if the cell is occupied
        if self.grid_[row][col] != "-":
            return False
        
        self.grid_[row][col] = player

        return True

    def check_for_winner(self):
        """
        Check for four consecutive pieces and return the winner
        """
        for row in range(8):
            for col in range(8):
                current = self.grid_[row][col]

                # Skip empty cells
                if current not in ("X", "O"):
                    continue

                # Check horizontal
                if col <= 4:
                    if all(self.grid_[row][col + i] == current for i in range(4)):
                        return current

                # Check vertical
                if row <= 4:
                    if all(self.grid_[row + i][col] == current for i in range(4)):
                        return current
        
        return " "