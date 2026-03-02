from MonteCarloTreeSearch import MonteCarloTreeSearch
from MonteCarloNode import MonteCarloNode
from TicTacToe import TicTacToe

def find_best_move(game):
    root = MonteCarloNode(game)
    best_move = MonteCarloTreeSearch(root).best_move()
    return best_move

def display_winner(winner):
    match winner:
        case -1:
            print("The human player won the game!")
        case 1:
            print("The AI won the game!")
        case 0:
            print("It's a draw!")
        
def play():
    game = TicTacToe()

    while True:
    
        game.display_board()

        print("Player's turn:\n")

        game.player_move()

        if game.evaluate_win() != 0 or game.evaluate_draw():
            break

        game.display_board()

        print("AI's turn:\n")
         
        move = find_best_move(game)

        game.move(move[0], move[1])

        if game.evaluate_win() != 0 or game.evaluate_draw():
            break
    
    game.display_board()
    winner = game.evaluate_win()
    display_winner(winner)
    
if __name__ == '__main__':
    play()

