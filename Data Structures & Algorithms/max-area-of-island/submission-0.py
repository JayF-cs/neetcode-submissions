class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        row = len(grid)
        col = len(grid[0])

        maxArea = 0

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    maxArea = max(maxArea, self.bfs(grid, i, j))

        return maxArea

    def bfs(self, grid: List[List[int]], row, col) -> int:

        r_len = len(grid)
        c_len = len(grid[0])

        count = 0
        q = deque()
        
        q.append((row,col))

        while q:
            r, c = q.popleft()
            if 0 <= r < r_len and 0 <= c < c_len and grid[r][c] == 1:
                count += 1;
                grid[r][c] = 0
                q.append((r+1,c))
                q.append((r-1,c))
                q.append((r, c+1))
                q.append((r, c-1))
        
        return count