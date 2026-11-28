class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
        IDEA
        - Binary Search for our target, but how would we split it?
        left = 0
        right = end of matrix
        mid should still be the same
        If we find target through mid, we can stop early and return, or otherwise I think we can return left
        But how do we do binary search on a graph?
        Using Example 1
        [[1,2,4,8],[10,11,12,13],[14,20,30,40]]
        left = [0,0], right = [2,3], mid = [1,1] or [1,2] (let's say [1,1] in this case)
        [[1,2,4,8],[10,11] SPLIT
        left = [0,0], right = [1,1], mid = [0,2] (val = 4)
        Current mental problem: Figuring out mid
        Usually it's (right - left) // 2, does this still hold for graphs?
        Using Example 1
        left = [0,0], right = [2,3], mid = [1,1]
        mid[0] = 2 - 0 // 2 =  1
        mid[1] = 3 - 0 // 2 = 1
        Seems like it does! SCRATCH THAT, because how do we do the while loop? Since usually its while left < right
        We could flatten it, so then we can just do regular binary search, since we just want to return True or False anyways
        '''
        flattened = [i for row in matrix for i in row]
        left = 0
        right = len(flattened) - 1
        while left < right:
            mid = left + (right - left) // 2
            if flattened[mid] == target:
                return True
            if flattened[mid] < target: # go to the rightside
                left = mid + 1
            else:
                right = mid - 1
        return flattened[left] == target