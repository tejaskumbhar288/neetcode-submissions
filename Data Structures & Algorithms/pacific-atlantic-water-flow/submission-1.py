class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        pacific = set()
        atlantic = set()
        directions = {
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        }

        def dfs(r, c, reachable):
            if (r, c) in reachable:
                return

            reachable.add((r, c))

            for (dr, dc) in directions:
                new_r = r + dr
                new_c = c + dc

                if new_r < 0 or new_r >= rows or new_c < 0 or new_c >= cols:
                    continue

                if heights[new_r][new_c] < heights[r][c]:
                    continue

                dfs(new_r, new_c, reachable)


        #pacific top and left
        for c in range(cols):
            dfs(0, c, pacific)

        for r in range(rows):
            dfs(r, 0, pacific)

        #atlantic down and right
        for c in range(cols):
            dfs(rows-1, c, atlantic)

        for r in range(rows):
            dfs(r, cols-1, atlantic)


        result = []

        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific and (r, c) in atlantic:
                    result.append([r, c])

        return result