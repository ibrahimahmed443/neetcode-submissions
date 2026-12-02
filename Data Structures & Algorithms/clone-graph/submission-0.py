"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        orig_to_copy = {}

        def clone(node):
            if node in orig_to_copy:
                return orig_to_copy[node]
            
            copy = Node(node.val)
            orig_to_copy[node] = copy
            for neighbor in node.neighbors:
                copy.neighbors.append(clone(neighbor))
            
            return copy
        
        return (clone(node) if node else None)
