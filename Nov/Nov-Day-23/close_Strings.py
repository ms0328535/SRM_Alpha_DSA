
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:

        if len(word1) != len(word2):
            return False

        if set(word1) != set(word2):
            return False

        freq1 = []
        freq2 = []

        for ch in set(word1):
            freq1.append(word1.count(ch))

        for ch in set(word2):
            freq2.append(word2.count(ch))

        freq1.sort()
        freq2.sort()

        return freq1 == freq2
