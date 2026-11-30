class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if self.explore(grid, row, col, visited):
                    count +=1
        
        return count
    
    def explore(self, grid, row, col, visited):
        if row < 0 or row >= len(grid): return False
        if col < 0 or col >= len(grid[0]): return False

        if (row, col) in visited: return False
        if grid[row][col] == '0': return False

        visited.add((row, col))

        self.explore(grid, row - 1, col, visited)
        self.explore(grid, row + 1, col, visited)
        self.explore(grid, row, col - 1, visited)
        self.explore(grid, row, col + 1, visited)

        return True

