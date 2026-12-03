
class Solution:
    def getKthFromLast(self, head, k):
        slow = head
        fast = head

        # Move fast pointer k steps
        for i in range(k):
            if fast is None:
                return -1
            fast = fast.next

        # Move both pointers together
        while fast is not None:
            slow = slow.next
            fast = fast.next

        return slow.data
