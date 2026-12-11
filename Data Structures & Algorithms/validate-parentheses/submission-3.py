class Solution:
    def isValid(self, s: str) -> bool:
        hashmap = {'(' : ')', '[' : ']', '{' : '}'}
        stack = deque()

        for c in s:
            if c in hashmap:
                stack.append(c)
            else:
                if len(stack) == 0 or c != hashmap[stack[-1]]:
                    return False
                else:
                    stack.pop()

        return len(stack) == 0