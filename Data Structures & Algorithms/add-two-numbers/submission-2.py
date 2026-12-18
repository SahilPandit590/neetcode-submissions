# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 is not None or l2 is not None or carry != 0:

            temp1 = 0
            temp2 = 0

            if l1 is not None:
                temp1 = l1.val
                l1 = l1.next

            if l2 is not None:
                temp2 = l2.val
                l2 = l2.next

            temp = temp1 + temp2 + carry

            dig = temp % 10
            carry = temp // 10

            current.next = ListNode(dig)
            current = current.next

        return dummy.next