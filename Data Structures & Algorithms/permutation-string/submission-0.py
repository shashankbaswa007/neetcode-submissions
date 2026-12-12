from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target_counter = Counter(s1)
        start_counter = Counter(s2[:len(s1)])
        left = 0
        if start_counter == target_counter:
            return True
        for right in range(len(s1), len(s2)):
            start_counter[s2[left]] -= 1
            if start_counter[s2[left]] == 0:
                del start_counter[s2[left]]
            left += 1
            start_counter[s2[right]] += 1
            if start_counter == target_counter:
                return True
        return False