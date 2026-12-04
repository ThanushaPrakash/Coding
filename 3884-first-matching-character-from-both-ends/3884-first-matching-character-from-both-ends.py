class Solution(object):
    def firstMatchingIndex(self, s):
        n = len(s)
        for i in range(len(s)):
            if s[i]!=s[n-i-1]:
                i+=1
            else:
                return i
        return -1
        """
        :type s: str
        :rtype: int
        """
        