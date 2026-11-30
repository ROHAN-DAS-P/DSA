class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        len1 = 0

        s = s.lstrip()
        s = s.rstrip()

        for i in range(len(s)):
            if s[i] == ' ':
                len1 = 0
            else:
                len1 += 1

        return len1
