from typing import Optional
from collections import defaultdict

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def frequenciesOfElements(self, head: Optional[ListNode]) -> Optional[ListNode]:
        hsh = dict()
        newHead = None
        while head:
            if head.val in hsh:
                hsh[head.val].val += 1
            else:
                hsh[head.val] = ListNode(1, newHead)
                newHead = hsh[head.val]
            head = head.next
        return newHead

    def frequenciesOfElements_1(self, head: Optional[ListNode]) -> Optional[ListNode]:
        hsh = defaultdict(int)
        node = head
        while node:
            hsh[node.val] += 1
            node = node.next
        dummy = ListNode()
        node = dummy
        for v in hsh.values():
            curr = ListNode(v)
            node.next = curr
            node = node.next
        return dummy.next

# Main section
#  Input: head = [1,1,2,1,2,3]
#  Output: [3,2,1]
#  
#  Input: head = [1,1,2,2,2]
#  Output: [2,3]
#  
#  Input: head = [6,5,4,3,2,1]
#  Output: [1,1,1,1,1,1]
#  











