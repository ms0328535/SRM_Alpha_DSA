
def printDLL(head):
    current = head
    tail = None

    print("Forward:", end=" ")

    while current:
        print(current.data, end=" ")
        tail = current
        current = current.next

    print()

    current = tail

    print("Backward:", end=" ")

    while current:
        print(current.data, end=" ")
        current = current.prev

    print()
