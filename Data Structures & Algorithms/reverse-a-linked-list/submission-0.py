# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        arr = []

        # Step 1: Extract values
        while current is not None:
            arr.append(current.val)
            current = current.next

        # Step 2: Reverse array
        for i in range(len(arr) // 2):
            j = len(arr) - i - 1
            arr[i], arr[j] = arr[j], arr[i]

        # Step 3: Create a new linked list
        dummy = ListNode()
        tail = dummy

        for value in arr:
            tail.next = ListNode(value)
            tail = tail.next

        return dummy.next

        
