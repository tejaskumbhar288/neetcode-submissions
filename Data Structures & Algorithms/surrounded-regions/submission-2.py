class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # 1. Find O's on the boundary
        # 2. DFS/BFS from those O's
        # 3. Mark every reachable O as SAFE
        # 4. Scan the board
        # 5. O  → X
        # 6. SAFE → O

        rows = len(board)
        cols = len(board[0])
        directions = {
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        }

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            if board[r][c] != "O":
                return

            board[r][c] = "T"

            for dr, dc in directions:
                new_r = r + dr
                new_c = c + dc

                dfs(new_r, new_c)

        #top and bottom
        for c in range(cols):
            if board[0][c] == "O":
                dfs(0, c)
            
            if board[rows-1][c] == "O":
                dfs(rows-1, c)

        #left and right
        for r in range(rows):
            if board[r][0] == "O":
                dfs(r, 0)

            if board[r][cols-1] == "O":
                dfs(r, cols-1)

        
        #now replace T with O and others with X
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "T":
                    board[r][c] = "O"
                else:
                    board[r][c] = "X"