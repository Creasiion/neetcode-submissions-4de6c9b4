import collections
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        '''
        amount = 4
        [2,2], [1,1,1,1], [2,1,1]
        min = 2
        

        amount = 3
        [1,1,1], [2,1]
        min = 2

        amount = 2, min = 1

        coinchange(list, 4) = 
        coinchange(list, 3) + 1 OR coinchange(list,2) + 1
        whichever is smaller, why?

        coinchange(list, 6) =
        coinchange(list, 5) + 1 OR coinchange(list, 4) + 1 OR coinchange(list, 1) + 1

        coinchange(list, amount) = min(amount - coins[i])
        '''
        memory = collections.defaultdict(lambda: float('inf'))
        for coin in coins:
            memory[coin] = 1
        memory[0] = 0
        start = min(coins) + 1
        for i in range(start, amount + 1):
            for coin in coins:
                if coin <= i:
                    memory[i] = min(memory[i], memory[i-coin] + 1)
        return memory[amount] if memory[amount] != float('inf') else -1