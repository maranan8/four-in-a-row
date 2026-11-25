import time

class Robot:
    def __init__(self, time_to_move):
        """
        Initialize the robot with a time limit
        """
        self.time_to_move = time_to_move
        self.start_time = 0

    def is_time_up(self):
        """
        Check if the thinking time has expired
        """
        return time.monotonic() - self.start_time >= self.time_to_move

    def cutoff_test(self, board, depth):
        """
        Check if the search should stop
        """
        return (depth == 0 or board.check_for_winner() != " " or board.is_full())

    def make_move(self, board):
        """
        Find and return the best move for the computer
        """
        self.start_time = time.monotonic()

        return self.iterative_deepening(board)
        
    def minimax(self, board, depth, alpha, beta, maximizing):
        """
        Search future moves using alpha-beta pruning
        """
        if self.is_time_up():
            raise TimeoutError
        
        # Base case
        if self.cutoff_test(board, depth):
            score = self.evaluate(board)

            # Prefer faster wins and delay losses
            if score == 9999:
                return score + depth

            if score == -9999:
                return score - depth

            return score

        # Computer's turn (MAX)
        if maximizing:
            best_score = float("-inf")

            for row, col in board.get_possible_moves():
                board.make_move("X", row, col)

                try:
                    score = self.minimax(board, depth - 1, alpha, beta, False)
                finally:
                    # Undo the simulated move
                    board.undo_move(row, col)

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                # Alpha-beta pruning
                if alpha >= beta:
                    break
            
            return best_score

        # Human's turn (MIN)
        else:
            best_score = float("inf")

            for row, col in board.get_possible_moves():
                board.make_move("O", row, col)

                try:
                    score = self.minimax(board, depth - 1, alpha, beta, True)
                finally:
                    # Undo simulated move
                    board.undo_move(row, col)
                
                best_score = min(best_score, score)
                beta = min(beta, best_score)

                # Alpha-beta pruning
                if alpha >= beta:
                    break
            
            return best_score

    def iterative_deepening(self, board):
        """
        Increase the search depth until time runs out
        """
        possible_moves = board.get_possible_moves()

        if not possible_moves:
            return None
        
        best_move = possible_moves[0]
        depth = 1

        while not self.is_time_up():
            current_best_move = None
            current_best_score = float('-inf')

            try:
                for row, col in possible_moves:
                    board.make_move("X", row, col)

                    try:
                        score = self.minimax(
                            board,
                            depth-1,
                            float("-inf"),
                            float("inf"),
                            False
                        )
                    finally:
                        board.undo_move(row, col)
                    
                    if score > current_best_score:
                        current_best_score = score
                        current_best_move = (row, col)
                    
                if current_best_move is not None:
                    best_move = current_best_move
                
                print(f"Completed depth: {depth}, "
                        f"Score: {current_best_score}, "
                        f"Move: {current_best_move}")
                depth += 1
            
            except TimeoutError:
                break
        
        return best_move



    def evaluate(self, board):
        """
        Evaluate the current board from the computer's perspective
        """
        winner = board.check_for_winner()

        if winner == "X":
            return 9999
        
        if winner == "O":
            return -9999

        if board.is_full():
            return 0

        score = 0
        weights = [0, 1, 10, 100, 9999]

        for row in range(8):
            for col in range(8):
                groups = []

                # Get horizontal group of four
                if col <= 4:
                    groups.append(board.grid[row][col:col + 4])

                # Get vertical group of four
                if row <= 4:
                    groups.append([board.grid[row + i][col] for i in range(4)])

                for group in groups:
                    x_count = group.count("X")
                    o_count = group.count("O")

                    # Score groups that aren't blocked
                    if o_count == 0:
                        score += weights[x_count]
                    elif x_count == 0:
                        score -= weights[o_count]

        return score