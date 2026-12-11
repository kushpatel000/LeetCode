# 3983. Subsequence After One Replacement [Medium]
# https://leetcode.com/problems/subsequence-after-one-replacement 

#  You are given two strings s and t consisting of lowercase English letters.
#  You may choose at most one index in s and replace the character at that index
#  with any lowercase English letter.
#  Return true if it is possible to make s a subsequence of t; otherwise, return
#  false.
#  Example 1:
#  Input: s = "cat", t = "chat"
#  Output: true
#  Explanation:
#  Replace s[1] from 'a' to 'h'. The resulting string is "cht".
#  "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in
#  order.
#  Example 2:
#  Input: s = "plane", t = "apple"
#  Output: false
#  Explanation:
#  The characters 'p', 'l', and 'e' can be matched in t, but the remaining
#  characters cannot be matched while preserving the required order.
#  Even after replacing any one character in s, it is impossible to make s a
#  subsequence of t.
#  Constraints:
#  1 <= s.length, t.length <= 10^5
#  s and t consist only of lowercase English letters.

###############################################################################
###############################################################################

from typing import List
import test_suite as ts

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(t)
        if len(s) > m: return False

        a = -1
        b = -1

        for c in s:
            nb = t.find(c, b+1)
            b = min(a+1, m if nb == -1 else nb)
            
            na = t.find(c, a+1)
            a = m if na == -1 else na

            if b >= m:
                return False
        
        return True
        

if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.canMakeSubsequence
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )