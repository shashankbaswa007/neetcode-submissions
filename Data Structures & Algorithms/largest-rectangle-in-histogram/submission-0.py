class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stk = []
        max_area = 0

        for i in range(len(heights) + 1):
            curr = heights[i] if i < len(heights) else 0

            while stk and curr < heights[stk[-1]]:
                height = heights[stk.pop()]

                width = i if not stk else i - stk[-1] - 1

                max_area = max(max_area, height * width)

            stk.append(i)

        return max_area