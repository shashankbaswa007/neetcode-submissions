class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) -1
        leftmax = 0
        rightmax = 0
        total = 0
        while left < right:
            if height[left] > height[right]:
                rightmax = max(rightmax, height[right])
                total += rightmax - height[right]
                right -= 1
            elif height[left] < height[right]:
                leftmax = max(leftmax, height[left])
                total += leftmax - height[left]
                left += 1
            else:
                leftmax = max(leftmax, height[left])
                total += leftmax - height[left]
                left += 1
        return total