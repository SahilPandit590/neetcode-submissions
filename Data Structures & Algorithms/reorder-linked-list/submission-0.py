# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        a=[]
        left = 0
        current = head
        while current is not None :
            a.append(current)
            current=current.next
            
        right = len(a)-1
        while left < right :
            nex = a[left].next
            a[left].next =a[right]
            a[right].next=nex
            left+=1
            right-=1
        
        a[left].next=None
        