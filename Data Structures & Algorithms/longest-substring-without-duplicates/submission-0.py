class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxlen = 0
        left = 0
        stk = set()
        for right in range(len(s)):
            while s[right] in stk:
                stk.remove(s[left])
                left += 1
            stk.add(s[right])
            maxlen = max(maxlen, right - left + 1)
        return maxlen