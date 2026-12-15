# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        ####mine

        curr = head
        l = 0
        while curr:
            curr = curr.next
            l += 1
        
        if l == n:
            return head.next

        
        rep = max(l-n-1, n-l)
       
        curr = head
        for _ in range(rep):
            curr = curr.next
        if curr.next:
            if curr.next.next:
                curr.next = curr.next.next
            else:
                curr.next = None
        return head