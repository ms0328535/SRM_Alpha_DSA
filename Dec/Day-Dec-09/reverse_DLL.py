""" Structure of Doubly Linked List Node
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
"""


class Solution:
    def reverse(self, head):
        current = head
        new_head = None

        while current:
            next_node = current.next

            current.next = current.prev
            current.prev = next_node

            new_head = current
            current = next_node

        return new_head
