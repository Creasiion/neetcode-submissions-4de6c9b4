class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        '''
        IDEA
        Using a stack, push numbers into it, and pop them when it's a symbol. We could pop till the end of the stack I believe if it's always a valid arr representation.
        We should probably store the current value of it somewhere, maybe with a calculation value
        i.e. Example 1 
        tokens = ["1","2","+","3","*","4","-"]
        stack [1]
        stack [1, 2]
        We see a plus - we do 2 + 1 so calculation = 3
        stack [3]
        We see a * - we do 3 * 3 = 9 so calculation = 9
        stack [4]
        We see a -, so we do calculation = 9 - 4 = 5

        based on this example, we're updating the value calculation everytime, something along the lines of
        while stack isn't empty
            calculation = calculation (current symbol we're at) stack.pop() i.e. calculation + 2
        
        '''

        stack = []
        calculation = int(tokens[0])
        operators = set(['+', '-', '*', '/'])
        for token in tokens:
            if token in operators:
                right = stack.pop()
                left = stack.pop()
                if token == '+':
                    calculation = left + right
                elif token == '-':
                    calculation = left - right
                elif token == '*':
                    calculation = left * right
                else:
                    calculation = int(left / right)
                stack.append(calculation)

            else:
                stack.append(int(token))
        return calculation