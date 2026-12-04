# 1201. Ugly Number III [Medium]
# https://leetcode.com/problems/ugly-number-iii 

#  An ugly number is a positive integer that is divisible by a, b, or c.
#  Given four integers n, a, b, and c, return the n^th ugly number.
#  Example 1:
#  Input: n = 3, a = 2, b = 3, c = 5
#  Output: 4
#  Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3^rd is 4.
#  Example 2:
#  Input: n = 4, a = 2, b = 3, c = 4
#  Output: 6
#  Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4^th is 6.
#  Example 3:
#  Input: n = 5, a = 2, b = 11, c = 13
#  Output: 10
#  Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5^th is 10.
#  Constraints:
#  1 <= n, a, b, c <= 10^9
#  1 <= a * b * c <= 10^18
#  It is guaranteed that the result will be in range [1, 2 * 10^9].

###############################################################################
###############################################################################

from typing import List
import test_suite as ts
from math import lcm
import heapq

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        nums = [(a,a), (b,b), (c,c)]
        # print(f'{n=:2d}      {nums=}')
        last = 0
        while n > 0:
            
            v,k = heapq.heappop(nums)
            heapq.heappush(nums, (v+k,k))

            if last != v: n -= 1
            
            last = v
            # print(f'{n=:2d} {v=:2d} {nums=}')
            
        return last

    def nthUglyNumber_seeded(self, n:int, a:int, b:int, c:int) -> int:
        nums = set()
        for v in [a,b,c]:
            nums.update([ i*v for i in range(1,n+1) ])
        return sorted(nums)[n-1]

    def nthUglyNumber_lcm(self, n:int, a:int, b:int, c:int) -> int:
        lab, lac, lbc, labc = lcm(a,b), lcm(a,c), lcm(b,c), lcm(a,b,c)
        
        def f(k:int) -> int:
            # returns the number of ugly numbers .le. k 
            A = k//a
            B = k//b
            C = k//c

            # pairwise overlaps, exclude
            AB = k//lab
            AC = k//lac
            BC = k//lbc

            # triplet re-include
            ABC = k//labc

            return A+B+C - AB - AC - BC + ABC

            return a_ + b_ + c_ - a_b - a_c - b_c

        lo, hi = 1, 2*10**9
        
        while hi > lo:
            m = (hi+lo)//2
            if f(m) >= n:
                hi = m
            else:
                lo = m+1

        return lo

if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.nthUglyNumber,
        # sol.nthUglyNumber_seeded
        sol.nthUglyNumber_lcm
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases[:-1],
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )