# Definition for singly-linked list.
# class ListNode:
from os import preadv
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        total_travese = self.countNode(head) - n
        prev = None
        current = head
        if total_travese == 0:
            return head.next
        while current:
            prev = current
            current = current.next
            total_travese -= 1
            if total_travese == 0:
                prev.next = current.next
                current = current.next
                break
        return head

    def countNode(self, head: Optional[ListNode]) -> int:
        current = head
        sz = 0
        while current:
            current = current.next
            sz += 1
        return sz
