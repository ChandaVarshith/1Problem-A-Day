class Solution:
    def minLights(self, lights: list[int]) -> int:
        N = len(lights)

        diff = [0 for _ in range(N + 1)]
        for i in range(N):
            diff[max(i - lights[i], 0)] += lights[i]
            diff[min(N - 1, i + lights[i]) + 1] -= lights[i]

        for i in range(1, N + 1):
            diff[i] += diff[i - 1]
        
        i = 0
        result = 0
        while i < N:
            if diff[i] == 0:
                result += 1
                i += 3
            else:
                i += 1
        
        return result