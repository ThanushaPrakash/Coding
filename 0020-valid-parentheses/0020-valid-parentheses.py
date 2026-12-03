class Solution(object):
    def isValid(self, s):
        seen = {'(':')','[':']','{':'}'}
        stack = []
        for c in s:
            if c in seen:
                stack.append(c)
            else:
                if not stack or seen[stack.pop()]!=c:
                    return False
        return not stack
        """
        :type s: str
        :rtype: bool
        """
        