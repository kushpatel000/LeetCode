# 1844. Replace All Digits with Characters [Easy]
# https://leetcode.com/problems/replace-all-digits-with-characters 

#  You are given a 0-indexed string s that has lowercase English letters in its
#  even indices and digits in its odd indices.
#  You must perform an operation shift(c, x), where c is a character and x is a
#  digit, that returns the x^th character after c.
#  For example, shift('a', 5) = 'f' and shift('x', 0) = 'x'.
#  For every odd index i, you want to replace the digit s[i] with the result of the
#  shift(s[i-1], s[i]) operation.
#  Return s after replacing all digits. It is guaranteed that shift(s[i-1], s[i])
#  will never exceed 'z'.
#  Note that shift(c, x) is not a preloaded function, but an operation to be
#  implemented as part of the solution.
#  Example 1:
#  Input: s = "a1c1e1"
#  Output: "abcdef"
#  Explanation: The digits are replaced as follows:
#  - s[1] -> shift('a',1) = 'b'
#  - s[3] -> shift('c',1) = 'd'
#  - s[5] -> shift('e',1) = 'f'
#  Example 2:
#  Input: s = "a1b2c3d4e"
#  Output: "abbdcfdhe"
#  Explanation: The digits are replaced as follows:
#  - s[1] -> shift('a',1) = 'b'
#  - s[3] -> shift('b',2) = 'd'
#  - s[5] -> shift('c',3) = 'f'
#  - s[7] -> shift('d',4) = 'h'
#  Constraints:
#  1 <= s.length <= 100
#  s consists only of lowercase English letters and digits.
#  shift(s[i-1], s[i]) <= 'z' for all odd indices i.

###############################################################################
###############################################################################

from typing import List
import test_suite as ts

class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c:str, x:str) -> str:
            return chr( ord(c)+int(x) )

        res = []
        for i, c in enumerate(s):
            if i % 2 == 0:
                res.append(c)
            else:
                res.append(chr( ord(s[i-1]) + int(c) ))

        return ''.join(res)

if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.replaceDigits
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )