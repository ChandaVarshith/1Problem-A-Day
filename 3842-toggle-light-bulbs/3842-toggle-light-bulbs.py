class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n = len(bulbs)
        mpp = Counter(bulbs)
        res = []
        for item,count in mpp.items():
            if count%2!=0:
                res.append(item)
        return sorted(res)