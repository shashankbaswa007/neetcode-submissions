class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checknum = set()
        for num in nums:
            if num not in checknum:
                checknum.add(num)
            else:
                return True
        return False
        