class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        left = [-1]*n
        right = [n]*n

        stk = []
        for i in range(n):
            while stk and heights[i] <= heights[stk[-1]]:
                stk.pop()
            left[i] = stk[-1] if stk else -1
            stk.append(i)
        stk = []
        for i in range(n-1, -1, -1):
            while stk and heights[i] <= heights[stk[-1]]:
                stk.pop()
            right[i] = stk[-1] if stk else n
            stk.append(i)
        maxarea = 0

        for i in range(n):
            w = right[i] - left[i] - 1
            h = heights[i]
            maxarea = max(maxarea, w*h)
        return maxarea