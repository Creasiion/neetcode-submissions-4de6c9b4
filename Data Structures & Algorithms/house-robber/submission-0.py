class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        IDEA
        Understand: Houses are in a row. We want to get the max amount of money we can by robbing these houses, BUT we can't rob houses right next to each other.

        That means we can either rob the house right next to us, OR skip it and use the next house instead
        i.e. i + 1, OR i + 2

        Building Up Example 1
        Smallest case is house only having 1 house available to rob
        [1]
        answer = 1
        Next smallest is only have 2 houses available to rob
        [1,1]
        answer = 1, because you can't ron adjacent houses
        When we have 3 houses to rob?
        [1,1,3]
        Options
        [1,1] OR [1,3]
        Answer = 4 since [1,3] gives us more money
        What about the 4?
        [1,1,3,3]
        [1,3] (from i=0 and 2) or [1,3] (i=1 and 3)
        Answer = 4

        What equation does this give us? 
        (i.e. coinchange(list, amount) = min(amount - coins[i]), which turned into min(memory[i], memory[i - coin] + 1) bottom-up)

        memory = {}
        rob(nums) = max(nums[i] + memory[i-2], memory[i-1])
        '''
        
        if len(nums) == 1: # Based on costraints, len(nums) could be 1
            return nums[0]

        memory = {}
        memory[0] = nums[0]
        memory[1] = max(nums[0], nums[1])

        for i in range(len(nums)):
            if i not in memory:
                memory[i] = max(nums[i] + memory[i-2], memory[i-1])

        return memory[len(nums)-1]