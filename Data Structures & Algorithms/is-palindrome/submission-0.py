class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        final_str = ''.join([char for char in s if char.isalnum()])
        left = 0
        right = len(final_str) - 1
        while left <= right:
            if final_str[left] != final_str[right]:
                return False
            left += 1
            right -= 1
        return True