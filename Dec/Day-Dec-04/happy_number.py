
class Solution:
    def isHappy(self, n):
        slow = n
        fast = n

        def getSum(num):
            total = 0

            while num > 0:
                digit = num % 10
                total += digit * digit
                num = num // 10

            return total

        while True:
            slow = getSum(slow)
            fast = getSum(getSum(fast))

            if fast == 1:
                return True

            if slow == fast:
                return False
