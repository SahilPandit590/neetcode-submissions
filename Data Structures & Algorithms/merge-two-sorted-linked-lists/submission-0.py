# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # i will write the solution in text 
        #first create a dummy linked list 
        # next take two pointers each traversing one linked list 
        #next check which of the pointer has small value(because the list is sorted we can use this approach)
        #then append it to the list and return that list 
        dummy = ListNode()
        tail = dummy

        p1 = list1
        p2 = list2

        while p1 and p2:

            if p1.val <= p2.val:
                tail.next = p1
                p1 = p1.next
            else:
                tail.next = p2
                p2 = p2.next

            tail = tail.next  # Move tail forward

        # Only after the loop finishes
        if p1:
            tail.next = p1
        else:
            tail.next = p2

        return dummy.next

        