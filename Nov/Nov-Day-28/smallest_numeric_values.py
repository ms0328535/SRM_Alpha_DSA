
class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
        result = ""

        for i in range(n):
            remaining = n - i - 1

            value = max(1, k - remaining * 26)

            result += chr(value + 96)

            k -= value

        return result
