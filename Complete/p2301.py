# 2301. Match Substring After Replacement [Hard]
# https://leetcode.com/problems/match-substring-after-replacement 

#  You are given two strings s and sub. You are also given a 2D character array
#  mappings where mappings[i] = [oldi, newi] indicates that you may perform the
#  following operation any number of times:
#  Replace a character oldi of sub with newi.
#  Each character in sub cannot be replaced more than once.
#  Return true if it is possible to make sub a substring of s by replacing zero or
#  more characters according to mappings. Otherwise, return false.
#  A substring is a contiguous non-empty sequence of characters within a string.
#  Example 1:
#  Input: s = "fool3e7bar", sub = "leet", mappings =
#  [["e","3"],["t","7"],["t","8"]]
#  Output: true
#  Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
#  Now sub = "l3e7" is a substring of s, so we return true.
#  Example 2:
#  Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
#  Output: false
#  Explanation: The string "f00l" is not a substring of s and no replacements can
#  be made.
#  Note that we cannot replace '0' with 'o'.
#  Example 3:
#  Input: s = "Fool33tbaR", sub = "leetd", mappings =
#  [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
#  Output: true
#  Explanation: Replace the first and second 'e' in sub with '3' and 'd' in sub
#  with 'b'.
#  Now sub = "l33tb" is a substring of s, so we return true.
#  Constraints:
#  1 <= sub.length <= s.length <= 5000
#  0 <= mappings.length <= 1000
#  mappings[i].length == 2
#  oldi != newi
#  s and sub consist of uppercase and lowercase English letters and digits.
#  oldi and newi are either uppercase or lowercase English letters or digits.

###############################################################################
###############################################################################

from typing import List
import test_suite as ts
# from collections import defaultdict
import string

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        remap = {
            c:{c}
            for c in string.ascii_letters + string.digits
        }
        for f,t in mappings:
            remap[f].add(t)

        # print(remap)
        def test_section(test:str) -> bool:
            if len(test) != len(sub):
                return False 

            # print(f'Checking: {test}, {sub}')
            for a,b in zip(test, sub):
                if a != b and a not in remap[b]:
                    return False

            return True

        N = len(sub)
        for i in range(len(s)):
            if test_section( s[i:i+N] ):
                return True

        return False


if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.matchReplacement
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )

    # print(string.ascii_letters)
    # print(string.digits)