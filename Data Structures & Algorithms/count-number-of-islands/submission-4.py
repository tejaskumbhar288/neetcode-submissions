class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])
        directions = {
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        }

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
                return

            grid[r][c] = "0"

            for dr, dc in directions:
                new_r = r + dr
                new_c = c + dc

                dfs(new_r, new_c)

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    count += 1

        return count

        

        