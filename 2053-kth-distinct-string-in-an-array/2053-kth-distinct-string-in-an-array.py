class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mpp = Counter(arr)
        n = len(mpp)
        count = 0
        for i,j in mpp.items():
            if j==1 and count+1 == k:
                return i
            elif j==1:
                count = count+1
        return ""