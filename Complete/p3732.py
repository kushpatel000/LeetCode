# 3732. Maximum Product of Three Elements After One Replacement [Medium]
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement 

#  You are given an integer array nums.
#  You must replace exactly one element in the array with any integer value in the
#  range [-10^5, 10^5] (inclusive).
#  After performing this single replacement, determine the maximum possible product
#  of any three elements at distinct indices from the modified array.
#  Return an integer denoting the maximum product achievable.
#  Example 1:
#  Input: nums = [-5,7,0]
#  Output: 3500000
#  Explanation:
#  Replacing 0 with -10^5 gives the array [-5, 7, -10^5], which has a product (-5)
#  * 7 * (-10^5) = 3500000. The maximum product is 3500000.
#  Example 2:
#  Input: nums = [-4,-2,-1,-3]
#  Output: 1200000
#  Explanation:
#  Two ways to achieve the maximum product include:
#  [-4, -2, -3] → replace -2 with 10^5 → product = (-4) * 10^5 * (-3) = 1200000.
#  [-4, -1, -3] → replace -1 with 10^5 → product = (-4) * 10^5 * (-3) = 1200000.
#  The maximum product is 1200000.
#  Example 3:
#  Input: nums = [0,10,0]
#  Output: 0
#  Explanation:
#  There is no way to replace an element with another integer and not have a 0 in
#  the array. Hence, the product of all three elements will always be 0, and the
#  maximum product is 0.
#  Constraints:
#  3 <= nums.length <= 10^5
#  -10^5 <= nums[i] <= 10^5

###############################################################################
###############################################################################

from typing import List
import test_suite as ts

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # otherwise choose the top two values (by absolute value)
        # return the product of those two times 10^5
        # you can always choose -10^5 or +10^5 based on which is needed to 
        # achieve the positive result

        a = 0
        b = 0
        for k in nums:
            c = abs(k)
            if c >= a:
                a, b = c, a
            elif c > b:
                b = c

        return a * b * 10**5



if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.maxProduct
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )