
class Solution:
    def countLetters(self, s: str) -> int:

        count = 0
        current = 0
        prev = ""

        for ch in s:

            if ch == prev:
                current += 1
            else:
                current = 1

            count += current
            prev = ch

        return count
