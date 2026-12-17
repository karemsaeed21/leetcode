class Solution:
    def reverseWords(self, s: str) -> str:
        new_string = ""
        s = s.split(" ")
        for i in range(len(s)):
            s[i] = s[i][::-1]
            new_string += s[i] + " "
        return new_string.strip()