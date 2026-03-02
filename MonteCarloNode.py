from TicTacToe import TicTacToe
from collections import defaultdict
import numpy as np
import random

'''
Adapted code from following sources:
https://int8.io/monte-carlo-tree-search-beginners-guide/#monte-carlo-tree-search--summary
https://github.com/int8/monte-carlo-tree-search
'''
class MonteCarloNode:
    def __init__(self, state, action=None, parent=None):
        self.children = []
        self.parent = parent
        self.state = state
        self.action = action
        self._number_of_visits = 0
        self._results = defaultdict(int)
        self._untried_actions = state.get_available_moves()
    
    @property
    def q(self):
        wins = self._results[-1 * self.state.current_player]
        losses = self._results[self.state.current_player]
        return wins - losses
    
    @property
    def n(self):
        return self._number_of_visits
    
    def best_child(self, c_coefficient=1.4):
        uct_weights = [
            (child.q / child.n) + c_coefficient * np.sqrt(np.log(self.n) / child.n)
            for child in self.children
        ]
        return self.children[np.argmax(uct_weights)]
    
    def _copy_state(self):
        copy = TicTacToe()
        copy.board = np.copy(self.state.board)
        copy.current_player = self.state.current_player
        return copy
    
    def expand(self):
        move = self._untried_actions.pop()
        new_state = self._copy_state()
        new_state.move(move[0], move[1])
        child_node = MonteCarloNode(new_state, action=move, parent=self)
        self.children.append(child_node)
        return child_node
    
    def is_fully_expanded(self):
        return len(self._untried_actions) == 0
    
    def is_terminal(self):
        return (not self.state.evaluate_win() == 0) or self.state.evaluate_draw()

    def rollout(self):
        rollout_state = self._copy_state()
        while rollout_state.evaluate_win() == 0 and not rollout_state.evaluate_draw():
            available_moves = rollout_state.get_available_moves()
            row, col = random.choice(available_moves)
            rollout_state.move(row, col)
        return rollout_state.evaluate_win()

    def back_propogate(self, result):
        self._number_of_visits += 1
        self._results[result] += 1
        if self.parent:
            self.parent.back_propogate(result)