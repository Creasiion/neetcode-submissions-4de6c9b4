class Solution:
    def coordinates(self, index: int, matrix: List[List[int]]) -> int:
        n = len(matrix[0])
        row = index // n
        col = index % n
        return matrix[row][col]
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
        SOLUTION THAT'S BETTER THAN MINE BUT SAME IDEA
        Instead of actually flattening the matrix, stand on business and figure out how to find the coordinates.
        Coordinates can be found by // and %, so then we aren't actually flattening the array itself. This means there's no preprocessing, which for my past solution would add O(m*n) space and take that same amount of time even though it isn't the main algorithm
        '''
        left = 0
        right = len(matrix) * len(matrix[0]) - 1
        while left <= right:
            mid = left + (right - left) // 2
            val = self.coordinates(mid, matrix)
            if val == target:
                return True
            if val < target:
                left = mid + 1
            else:
                right = mid - 1
        return False