"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
from collections import deque

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return

        def bfs(root):
            q = deque()
            q.append(root)
            while q:
                length = len(q)
                # print("start")
                # for i in range(len(q)):
                #     print(q[i].val)
                for i in range(length - 1):
                    q[i].next = q[i + 1]
                for i in range(length):
                    popped = q.popleft()
                    if popped.left:
                        q.append(popped.left)
                    if popped.right:
                        q.append(popped.right)
        
        bfs(root)
        return root