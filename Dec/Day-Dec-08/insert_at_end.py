
class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def insertAtEnd(head, x):
    new_node = Node(x)

    if head is None:
        return new_node

    current = head

    while current.next is not None:
        current = current.next

    current.next = new_node
    new_node.prev = current

    return head