class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges)

        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        ans = 0
        for i, item in adj.items():
            if len(item) == n:
                ans = i        

        return ans