
class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def insertAtBeginning(head, key):
    new_node = Node(key)

    if head is None:
        return new_node

    new_node.next = head
    head.prev = new_node

    return new_node