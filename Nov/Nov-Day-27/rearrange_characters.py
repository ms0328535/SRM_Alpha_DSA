
class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:

        freq1 = {}
        freq2 = {}

        # Count characters in s
        for ch in s:
            if ch in freq1:
                freq1[ch] += 1
            else:
                freq1[ch] = 1

        # Count characters in target
        for ch in target:
            if ch in freq2:
                freq2[ch] += 1
            else:
                freq2[ch] = 1

        answer = len(s)

        # Find minimum possible copies
        for ch in freq2:

            if ch not in freq1:
                return 0

            copies = freq1[ch] // freq2[ch]

            if copies < answer:
                answer = copies

        return answer
