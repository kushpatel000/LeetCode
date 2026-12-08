# 2256. Minimum Average Difference [Medium]
# https://leetcode.com/problems/minimum-average-difference 

#  You are given a 0-indexed integer array nums of length n.
#  The average difference of the index i is the absolute difference between the
#  average of the first i + 1 elements of nums and the average of the last n - i -
#  1 elements. Both averages should be rounded down to the nearest integer.
#  Return the index with the minimum average difference. If there are multiple such
#  indices, return the smallest one.
#  Note:
#  The absolute difference of two numbers is the absolute value of their
#  difference.
#  The average of n elements is the sum of the n elements divided (integer
#  division) by n.
#  The average of 0 elements is considered to be 0.
#  Example 1:
#  Input: nums = [2,5,3,9,5,3]
#  Output: 3
#  Explanation:
#  - The average difference of index 0 is: |2 / 1 - (5 + 3 + 9 + 5 + 3) / 5| = |2 /
#  1 - 25 / 5| = |2 - 5| = 3.
#  - The average difference of index 1 is: |(2 + 5) / 2 - (3 + 9 + 5 + 3) / 4| = |7
#  / 2 - 20 / 4| = |3 - 5| = 2.
#  - The average difference of index 2 is: |(2 + 5 + 3) / 3 - (9 + 5 + 3) / 3| =
#  |10 / 3 - 17 / 3| = |3 - 5| = 2.
#  - The average difference of index 3 is: |(2 + 5 + 3 + 9) / 4 - (5 + 3) / 2| =
#  |19 / 4 - 8 / 2| = |4 - 4| = 0.
#  - The average difference of index 4 is: |(2 + 5 + 3 + 9 + 5) / 5 - 3 / 1| = |24
#  / 5 - 3 / 1| = |4 - 3| = 1.
#  - The average difference of index 5 is: |(2 + 5 + 3 + 9 + 5 + 3) / 6 - 0| = |27
#  / 6 - 0| = |4 - 0| = 4.
#  The average difference of index 3 is the minimum average difference so return 3.
#  Example 2:
#  Input: nums = [0]
#  Output: 0
#  Explanation:
#  The only index is 0 so return 0.
#  The average difference of index 0 is: |0 / 1 - 0| = |0 - 0| = 0.
#  Constraints:
#  1 <= nums.length <= 10^5
#  0 <= nums[i] <= 10^5

###############################################################################
###############################################################################

from typing import List
import test_suite as ts

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        N = len(nums)
        for i in range(1, N):
            nums[i] = nums[i] + nums[i-1]        

        def avg_diff(i:int) -> int:
            if N-i-1 == 0: 
                # print(f'{i:2d}: {nums[-1]}/{N} - 0')
                return nums[-1] // N


            a = nums[i]
            b = nums[N-1] - nums[i]
            # print(f'{i:2d}: {a}/{i+1} - {b}/{N-i}')
            return abs(a//(i+1) - b//(N-i-1))

        diffs = [avg_diff(i) for i in range(N)]
        # print(diffs)
        return diffs.index(min(diffs))
            


if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.minimumAverageDifference
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )