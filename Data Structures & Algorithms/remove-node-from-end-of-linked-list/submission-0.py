# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # i need to traverse to 
        current = head
        count = 0

        while current:
            count += 1
            current = current.next

        rem = count - n + 1

        dummy = ListNode(0)
        dummy.next = head

        previous = dummy

        for i in range(rem - 1):
            previous = previous.next

        delnode = previous.next
        previous.next = delnode.next

        return dummy.next