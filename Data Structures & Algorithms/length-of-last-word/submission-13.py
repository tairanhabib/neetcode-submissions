class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        words = [word for word in s.split() if " " not in word]

        print(words)

        return len(words[-1])
        