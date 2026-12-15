# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# here we are using a dummy node stratergy to solve this question 
#classicaly we need something which should be pointing to the list while we create a new list so we introduce a dummy node here 
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-1)
        current = dummy 
        l1=list1
        l2=list2
        while l1 and l2:
            if l1.val<l2.val:
                current.next = l1
                l1=l1.next
            else :
                current.next = l2
                l2=l2.next
            current = current.next
        if l1:
            current.next = l1
        else :
            current.next=l2
        return dummy.next
        