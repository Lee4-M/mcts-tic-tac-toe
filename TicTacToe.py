import numpy as np

class TicTacToe:
    
    DIMENSION = 3

    def __init__(self):
        self.board = np.zeros((self.DIMENSION, self.DIMENSION))
        self.current_player = -1

    def display_board(self):
        print(self.board)
        print("\n")

    '''
    Read input from human player and update board position
    '''
    def player_move(self):
        while True:
            try:
                position = int(input(f"Player, choose a position (1-{self.DIMENSION * self.DIMENSION}): "))

                if position < 1 or position > self.DIMENSION * self.DIMENSION:
                    print("Invalid position. Please enter a position (1-9)")
                    continue

                row = (position - 1) // self.DIMENSION
                column = (position - 1) % self.DIMENSION

                if self.board[row, column] == 0:
                    self.move(row, column)
                    break
                else:
                    print("Position already taken")
            except ValueError:
                print("Invalid input. Please enter a number (1-9)")

    '''
    Read coordinate input and update board position
    We use this for the Monte Carlo Tree Search.
    '''
    def move(self, row, column):
        self.board[row, column] = self.current_player
        self.switch_player()

    def _check_available_moves(self):
        moves = []

        for row in range(self.DIMENSION):
            for col in range(self.DIMENSION):
                if self.board[row, col] == 0:
                    moves.append((row, col))

        return moves
    
    def get_available_moves(self):
        return self._check_available_moves()
    
    def evaluate_win(self):
        for player in [1, -1]:
            for row in self.board:
                if all([cell == player for cell in row]):
                    return player
                        
            for col in range(self.DIMENSION):
                if all([self.board[row, col] == player for row in range(self.DIMENSION)]):
                    return player
            
            if all([self.board[i, i] == player for i in range(self.DIMENSION)]):
                return player
            
            if all([self.board[i, self.DIMENSION - 1 - i] == player for i in range(self.DIMENSION)]):
                return player
        
        return 0

    def evaluate_draw(self):
        return not np.any(self.board == 0)
    
    def switch_player(self): 
        self.current_player *= -1