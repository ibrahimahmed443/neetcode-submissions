class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        max_area = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                area = self.explore(grid, row, col, visited)
                max_area = max(area, max_area)
        
        return max_area

    def explore(self, grid, row, col, visited):
        if row < 0 or row >= len(grid): return 0
        if col < 0 or col >= len(grid[0]): return 0

        if (row, col) in visited: return 0
        if grid[row][col] == 0: return 0

        visited.add((row, col))
        area = 1
        area += self.explore(grid, row - 1, col, visited)
        area += self.explore(grid, row + 1, col, visited)
        area += self.explore(grid, row, col - 1, visited)
        area += self.explore(grid, row, col + 1, visited)

        return area
