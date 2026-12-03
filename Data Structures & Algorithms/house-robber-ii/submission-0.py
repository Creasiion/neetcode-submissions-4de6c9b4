class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        IDEA
        To me, this is just a follow-up to house robber:

        if len(nums) == 1: # Based on costraints, len(nums) could be 1
            return nums[0]

        memory = {}
        memory[0] = nums[0]
        memory[1] = max(nums[0], nums[1])

        for i in range(2,len(nums)):
            memory[i] = max(nums[i] + memory[i-2], memory[i-1])

        return memory[len(nums)-1] 

        The follow-up I'm imaging is someone asking "What if the houses are in a circle now?"

        Going over example 1:
        [3] one house result would be 3
        [3,4] two houses result would be 4
        [3,4,3]
        Options are [3], [4], and [3] because unlike the first version we cant do [3,3]

        Example 2
        [2] -> 2
        [2,9] -> 9
        [2,9,8] -> 9
        [2,9,8,3] options -> [2,8] = 10 or [9,3] = 12 -> 12
        [2,9,8,3,6] options -> [2,8] = 10, [9,3] = 12, [9,6] = 15, [8,6] = 14, [3,9] -> 15 

        Seems the main thing impacted is the start and end house. They cant appear in the same subset, just like the adjacent values. Either we can read in the list and get rid of those start/end individually to calculate, or use modulo. From GPT: "Modulo solves circular indexing, but it doesn't automatically solve circular dependencies or enforce circular constraints." AKA let's just exclude one or the other
        '''
        if len(nums) == 1:
                return nums[0]

        def robHouse(nums): # Solution to House Robber I
            if len(nums) == 1:
                return nums[0]

            memory = {}
            memory[0] = nums[0]
            memory[1] = max(nums[0], nums[1])

            for i in range(2,len(nums)):
                memory[i] = max(nums[i] + memory[i-2], memory[i-1])

            return memory[len(nums)-1]
        startHouse = robHouse(nums[1:]) #first house excluded
        endHouse = robHouse(nums[:-1]) #last house excluded

        return max(startHouse, endHouse)