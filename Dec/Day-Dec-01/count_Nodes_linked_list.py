
class Solution:
    def getCount(self, head):
        count = 0
        current = head

        while current:
            count += 1
            current = current.next

        return count
