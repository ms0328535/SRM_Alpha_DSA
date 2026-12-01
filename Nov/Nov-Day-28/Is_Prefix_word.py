
class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = sentence.split()

        for i in range(len(words)):
            word = words[i]

            if len(searchWord) <= len(word):
                match = True

                for j in range(len(searchWord)):
                    if word[j] != searchWord[j]:
                        match = False
                        break

                if match:
                    return i + 1

        return -1
