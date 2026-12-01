class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        minLen = len(strs[0])

        for s in strs:
            minLen = min(minLen, len(s))

        res = []
        for i in range(minLen):

            # Current character (must be the same
            # in all strings to be a part of result)
            ch = strs[0][i]

            for s in strs:
                if s[i] != ch:
                    return "".join(res)

            # Append to result
            res.append(ch)

        return "".join(res)