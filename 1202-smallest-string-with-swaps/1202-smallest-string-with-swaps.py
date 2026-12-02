class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adj = [[] for _ in range(n)]

        for e in pairs:
            u, v = e[0], e[1]

            adj[u].append(v)
            adj[v].append(u)

        vis = [False] * n
        def f(node, component):
            vis[node] = True
            component.append(node)

            for nd in adj[node]:
                if not vis[nd]:
                    f(nd, component)

        ans = list(s)
        for i in range(n):
            component = []
            if not vis[i]:
                f(i, component)

                chars = sorted(s[idx] for idx in component)
                component.sort()

                for idx, ch in zip(component, chars):
                    ans[idx] = ch

        return "".join(ans)