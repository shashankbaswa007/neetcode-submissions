class Solution:
    def jump(self, nums: List[int]) -> int:
        gas = 0
        best = 0
        count = 0
        for i in range(len(nums)-1):
            best = max(best, nums[i]+i)
            if gas < 0:
                return False
            if gas == 0:
                count += 1
                gas = best - i
            gas -= 1
        return count
            