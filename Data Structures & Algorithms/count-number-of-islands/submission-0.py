class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])

        count = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    count += 1
                    self.bfs(grid, i, j)

        return count

    def bfs(self, grid: List[List[stri]], row: int, col: int) -> None:
        
        r_len = len(grid)
        c_len = len(grid[0])

        queue = deque()

        queue.append((row, col))

        while queue:
            r, c = queue.popleft()

            if 0 <= r < r_len and 0 <= c < c_len and grid[r][c] == '1':
                grid[r][c] = '0'
                queue.append((r+1, c))
                queue.append((r, c+1))
                queue.append((r - 1, c))
                queue.append((r, c - 1))
