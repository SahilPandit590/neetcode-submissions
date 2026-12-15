# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
#this solution uses 3 pointers to reverse a list and resolves in O(n) time with O(1) space as there are only 3 pointers which we have used here 
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None 
        current = head 
        while current!=None:
            next_n = current.next
            current.next = prev
            prev=current
            current = next_n
        return prev
        