class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp = ""
        m = len(words)
        for i in range(0,m):
            temp = temp + words[i]
            if temp == s:
                return True
        return False