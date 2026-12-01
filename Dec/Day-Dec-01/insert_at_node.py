class Solution:
    def insertAtBeginning(self, head, key):
        new_node = Node(key)

        # Case 1: The list is empty
        if head is None:
            new_node.next = new_node
            return new_node

        # Case 2: Traverse to the last node
        current = head
        while current.next is not None and current.next != head:
            current = current.next

        # Update pointers to insert new_node at the beginning
        new_node.next = head
        current.next = new_node

        return new_node
