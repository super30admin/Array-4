class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()

        total = 0

        # Pair adjacent numbers and take the smaller one
        for i in range(0, len(nums), 2):
            total += nums[i]

        return total

# Time Complexity: O(n log n) - Sorting takes O(n log n).
# Space Complexity: O(1) auxiliary space, assuming in-place sorting.

# We need to divide the array into pairs and maximize the sum of the minimum value from each pair.


# Sort the array first. Pair adjacent numbers and add the smaller number from each pair.

# Why? We want to pair smaller numbers with numbers close to them, so we don't waste larger numbers.