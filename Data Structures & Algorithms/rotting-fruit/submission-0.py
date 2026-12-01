from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        '''
        MY ANSWER FROM LEETCODE
        Using queue/BFS: We could start at the root, check if it's rotten or not and if it is, infect the other and it's 4-directional neighbors. We ignore when the neighbor is 0. Similar to number of islands I think

        minutes are represented by each level, so we need an int count
        '''

        # Check if the grid is empty
        if not grid:
            return []
        
        directions = ((0,1),(0,-1),(1,0),(-1,0))
        rows = len(grid)
        cols = len(grid[0])
        minsPassed = 0
        freshOranges = 0 # Need a tracker for oranges so we know whether or not we got rid of ALL of them.
        queue = deque() # queue to traverse graph
        for row in range(rows):
            for col in range(cols):
                # Add rotten to the queue - these will act as our starting points/roots when doing BFS
                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    freshOranges += 1
        
        while queue and freshOranges > 0:
            minsPassed += 1
            level_size = len(queue)
            for _ in range(level_size):
                row, col = queue.popleft()
                for dx, dy in directions:
                    # get the next coord index from that specific direction
                    x = row + dx
                    y = col + dy

                    # If those coords are out of bounds, ignore
                    if x < 0 or x == rows or y < 0 or y == cols:
                        continue
                    # Check if the oranges are fresh - if so, make it rotten, add it to the queue and udpdate fresh counter
                    if grid[x][y] == 1:
                        grid[x][y] = 2
                        queue.append((x,y))
                        freshOranges -= 1

        return minsPassed if freshOranges == 0 else -1