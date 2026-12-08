class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            # Either continue the previous subarray or start fresh
            current_sum = max(nums[i], current_sum + nums[i])

            # Keep track of the largest sum found so far
            max_sum = max(max_sum, current_sum)

        return max_sum

# Time Complexity: O(n) - We visit every element once.
# Space Complexity: O(1) - We only use two variables.

# We need to find the contiguous subarray with the largest sum.. Should I continue adding to my previous subarray, or should I start a new subarray from this element?
# - If the previous sum is positive, continuing can help i think
# - If the previous sum is negative, it's better to start fresh.