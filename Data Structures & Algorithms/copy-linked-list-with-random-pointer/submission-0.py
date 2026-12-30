"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        tableMap ={}
        current = head
        dummyNode =Node(0)
        tailNode = dummyNode
        while current:
            newNode = Node(current.val) 
            tailNode.next =newNode
            tailNode = tailNode.next
            tableMap[current] = newNode
            current = current.next
        current= head
        while current:
            if current.random:
                tableMap[current].random = tableMap[current.random]
            else:
                tableMap[current].random = None
            current = current.next
        return dummyNode.next