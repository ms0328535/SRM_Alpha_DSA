
def deleteNthFromEnd(head, n):
    fast = head

    for i in range(n):
        if fast is None:
            return head
        fast = fast.next

    if fast is None:
        new_head = head.next

        if new_head:
            new_head.prev = None

        return new_head

    slow = head

    while fast.next:
        fast = fast.next
        slow = slow.next

    target = slow.next

    slow.next = target.next

    if target.next:
        target.next.prev = slow

    return head
