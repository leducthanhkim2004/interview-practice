# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #  take 2 halves:
        fast, slow = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        head = self.devideNode(head, slow)
        # print("node after break")
        # self.printNode(head)
        slow = self.reverseList(slow)
        # print("slow node for reversed")
        # self.printNode(slow)
        temp = head
        head = self.mergeTwoList(temp, slow)
        self.printNode(head=head)

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        while current:
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode
        return prev

    def devideNode(self, head: Optional[ListNode], slow: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        while current:
            if current.next == slow:
                current.next = None
                break
            current = current.next
        return head

    def printNode(self, head: Optional[ListNode]) -> None:
        current = head
        while current:
            current = current.next

    def mergeTwoList(
        self, head: Optional[ListNode], slow: Optional[ListNode]
    ) -> Optional[ListNode]:
        if head is None or slow is None:
            return head or slow
        first = head
        second = slow 
        prevFirst ,prevSecond =None,None
        while first and second:
            nextFirst = first.next
            nextSecond = second.next
            first.next =second 
            second.next =nextFirst
            prevFirst=first
            prevSecond=second
            first= nextFirst
            second= nextSecond
        # if first null
        if first:
            prevFirst.next= first
        if second:
            prevSecond.next = second 
        self.printNode(head)
        return head 