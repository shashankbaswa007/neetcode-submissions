from collections import deque

class Solution(object):

    def maxSlidingWindow(self, nums, k):
        que = deque()
        ans = []
        for i in range(len(nums)):
            if que and que[0] <= i-k:
                que.popleft()
            while que and nums[que[-1]] <= nums[i]:
                que.pop()
            que.append(i)
            if i >= k-1:
                ans.append(nums[que[0]])
        return ans
