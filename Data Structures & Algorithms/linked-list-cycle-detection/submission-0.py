# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # so we can detect the cycle by traversing the whole list and when an element appears twice we can say that it has a loop ?
        visited = set()
        current = head
        while current :
            if current in visited :
                return True 
            visited.add(current)
            current = current.next
        return False  
        