# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        current_1 = l1
        current_2 = l2
        carry = 0
        dummy =ListNode(0)
        current_res= dummy
        while current_1 or current_2 or carry:
            digit_1 = current_1.val if current_1 else 0
            digit_2 = current_2.val if current_2 else 0
            sum_val = digit_1 + digit_2 + carry
            sum_digit, carry = sum_val % 10, sum_val //10 
            current_res.next = ListNode(sum_digit)
            current_res= current_res.next
            current_1 =current_1.next if current_1 else None
            current_2 =current_2.next if current_2 else None
        
        return dummy.next
