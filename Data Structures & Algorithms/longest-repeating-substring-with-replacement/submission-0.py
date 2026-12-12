from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        maxfreq = 0
        count = defaultdict(int)
        for right in range(len(s)):
            count[s[right]] += 1
            maxfreq = max(maxfreq, count[s[right]])
            if (right - left + 1) - maxfreq > k:
                count[s[left]] -= 1
                left += 1
        return right - left + 1