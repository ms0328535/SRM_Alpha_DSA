class Solution:
    def addOne(self, head):
        def reverse(head):
            prev = None
            current = head

            while current:
                next_node = current.next
                current.next = prev
                prev = current
                current = next_node

            return prev

        head = reverse(head)

        current = head
        carry = 1
        prev = None

        while current and carry:
            total = current.data + carry
            current.data = total % 10
            carry = total // 10

            prev = current
            current = current.next

        if carry:
            prev.next = Node(carry)

        return reverse(head)