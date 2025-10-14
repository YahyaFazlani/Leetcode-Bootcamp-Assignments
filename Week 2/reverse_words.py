class Solution:
    def reverseWords(self, s: str) -> str:
        curr_word = []
        words = []
        for i in range(len(s)-1, -1, -1):
            if s[i] != " ":
                curr_word.append(s[i])
            if (s[i] == " " or i == 0) and curr_word != []:
                print(curr_word[::-1])
                words.append("".join(reversed(curr_word)))
                curr_word = []

        return " ".join(words)
