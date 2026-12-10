
def deleteAtPosition(head, pos):
    if head is None:
        return None

    current = head

    for i in range(pos):
        if current is None:
            return head
        current = current.next

    if current is None:
        return head

    if current.prev:
        current.prev.next = current.next
    else:
        head = current.next

    if current.next:
        current.next.prev = current.prev

    return head
