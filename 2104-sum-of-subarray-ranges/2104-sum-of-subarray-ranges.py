class Solution:
    def nsee(self,arr: list[int]) -> list[int]:
        st = []
        n = len(arr)
        res = [0]*n
        for i in range(n-1,-1,-1):
            while st and arr[st[-1]] >= arr[i]:
                st.pop()
            res[i] = n if not st else st[-1]
            st.append(i)
        return res
    
    def psee(self, arr: list[int])->list[int]:
        n = len(arr)
        st = []
        res = [0]*n
        for i in range(0,n):
            while st and arr[st[-1]]>arr[i]:
                st.pop()
            res[i] =  -1 if not st else st[-1]
            st.append(i)
        return res
    
    def ngee(self,arr: list[int])-> list[int]:
        st = []
        n = len(arr)
        res = [0]*n
        for i in range(n-1,-1,-1):
            while st and arr[st[-1]]<=arr[i]:
                st.pop()
            res[i] = n if not st else st[-1]
            st.append(i)
        return res

    def pgee(self,arr:list[int])->list[int]:
        st = []
        n = len(arr)
        res = [0]*n
        for i in range(0,n):
            while st and arr[st[-1]]<arr[i]:
                st.pop()
            res[i] = -1 if not st else st[-1]
            st.append(i)
        return res

    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        sum = 0
        nse =self.nsee(nums)
        nge =self.ngee(nums)
        pse =self.psee(nums)
        pge =self.pgee(nums)
        for i in range(0,n):
            rightMin  = nse[i] - i
            leftMin = i - pse[i]
            rightMax = nge[i] -i
            leftMax = i - pge[i]
            miniContribution = nums[i] * leftMin * rightMin
            maxiContribution = nums[i] * leftMax * rightMax
            sum = sum + maxiContribution - miniContribution
        return sum