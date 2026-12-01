class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        '''
        REDO ATTEMPT YAP
        We need to go through every part of the graph, and see what 1's are connected to one another. Since we need to see the 1's connected we'd prob need some kind of seen set.
        When we're at a 1, we need to check up, down, left, and right since they're only formed horizontally or vertically. I think we'd know an island is done once the surrounding values are 0 OR if they're next to a 1 it's already in the seen set
        Also need to make sure we don't go past the edges

        pseudo
        set = {}
        directions = [up, down, left, right coords]
        island = 0
        def isValid(currX, currY, grid):
            return if x is valid AND if y is valid
        def explore():
            set.add(coord)
            for direction in direction:
                nextX = currX + directionX
                nextY = currY + directionY
                if isValid(coord) and not seen yet:
                    explore(nextX, nextY)
        for coord in grid:
            if coord not in set and is 1:
                explore it
                set.add(coord)
                island += 1
        return island
        '''
        seen = set()
        numIslands = 0
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        numRows = len(grid)
        numCols = len(grid[0])

        def isValid(row, col):
            return 0 <= row < numRows and 0 <= col < numCols

        def explore(row,col):
            seen.add((row,col))
            for direction in directions:
                nextX = row + direction[0]
                nextY = col + direction[1]
                if isValid(nextX,nextY) and (nextX, nextY) not in seen and grid[nextX][nextY] == "1":
                    explore(nextX, nextY)

        for row in range(numRows):
            for col in range(numCols):
                if (row,col) not in seen and grid[row][col] == '1':
                    explore(row,col)
                    seen.add((row,col))
                    numIslands += 1
        return numIslands