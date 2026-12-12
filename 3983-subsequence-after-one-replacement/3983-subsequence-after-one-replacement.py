class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        N, M = len(s), len(t)

        j = N - 1
        SS = [-1] * M
        for i in range(M - 1, -1, -1):
            SS[i] = j

            if t[i] == s[j]:
                j -= 1
        
        j = 0
        for i in range(M):
            if j >= SS[i]:
                return True
            if s[j] == t[i]:
                j += 1

        return False