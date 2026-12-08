class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        n = len(nums)
        i = n - 2

        # Find the first number from the right that is smaller than its next number
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        if i >= 0:
            j = n - 1

            # Find the next bigger number and swap it with the pivot
            while nums[j] <= nums[i]:
                j -= 1

            nums[i], nums[j] = nums[j], nums[i]

        # Reverse the part after the pivot to get the smallest possible order
        left, right = i + 1, n - 1

        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

# Time Complexity: O(n) - We scan and reverse parts of the array.
# Space Complexity: O(1) - Everything is done in the original array.
# 1. Find the pivot: Start from the right and find the first number smaller than the number next to it.
# 2. Find the next bigger number: From the right, find the first number greater than the pivot. Swap them.
# 3. Reverse the remaining part: Reverse everything after the pivot to get the smallest possible ending.
# There is no pivot because the entire array is descending.

# That means this is already the largest possible permutation.

# So we reverse the entire array