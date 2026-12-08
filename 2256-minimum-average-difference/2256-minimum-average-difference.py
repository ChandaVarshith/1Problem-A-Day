class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        mini = 10**18
        idx = 0
        pref = [0]*n
        suff = [0]*n
        pref[0] = nums[0]
        suff[n-1] = nums[n-1]
        for i in range(1,n):
            pref[i] = pref[i-1]+nums[i]
        for i in range(n-2,-1,-1):
            suff[i] = suff[i+1]+nums[i]
        

        for i in range(0,n):
            first = pref[i]//(i+1)
            last = 0
            if i+1<n:
                last = suff[i+1]//(n-i-1)
            curr = abs(first-last)
            
            if curr<mini:
                idx = i
                mini = abs( first - last )
            
            print(mini,end = " ")
        
        return idx