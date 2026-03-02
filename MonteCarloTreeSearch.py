'''
Adapted code from following sources:
https://int8.io/monte-carlo-tree-search-beginners-guide/#monte-carlo-tree-search--summary
https://github.com/int8/monte-carlo-tree-search
'''
class MonteCarloTreeSearch(object):
    def __init__(self, node):
        self.root = node

    def best_move(self, iterations=1000):
        for _ in range(iterations):
            v = self._tree_policy()
            result = v.rollout()
            v.back_propogate(result)
        return self.root.best_child(c_coefficient=0).action

    def _tree_policy(self):
        current_node = self.root
        while not current_node.is_terminal():
            if not current_node.is_fully_expanded():
                return current_node.expand()
            else:
                current_node = current_node.best_child()
        return current_node     