from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        
        # left[i]: longest arithmetic subarray ending at i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
        
        # right[i]: longest arithmetic subarray starting at i
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
        
        ans = 2
        for i in range(n):
            # Option 1: Extend the subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            
            # Option 2: Extend the subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            
            # Option 3: Bridge nums[i - 1] and nums[i + 1] via nums[i]
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                curr = 3  # nums[i - 1], new nums[i], nums[i + 1]
                
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    curr += left[i - 1] - 1
                if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
                    curr += right[i + 1] - 1
                    
                ans = max(ans, curr)
                
        return ans
