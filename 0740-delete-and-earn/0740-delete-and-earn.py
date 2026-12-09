
class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:

        points = [0] * (max(nums) + 1)

        # Calculate total points for each number
        for num in nums:
            points[num] += num

        # Dynamic Programming
        take = 0
        skip = 0

        for point in points:
            new_take = skip + point
            new_skip = max(take, skip)

            take = new_take
            skip = new_skip

        return max(take, skip)
