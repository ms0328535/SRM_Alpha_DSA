
class Solution:
    def longestWord(self, words: list[str]) -> str:
        word_set = set(words)
        answer = ""

        for word in words:
            valid = True

            for i in range(1, len(word) + 1):
                prefix = word[:i]

                if prefix not in word_set:
                    valid = False
                    break

            if valid:
                if len(word) > len(answer):
                    answer = word
                elif len(word) == len(answer) and word < answer:
                    answer = word

        return answer
