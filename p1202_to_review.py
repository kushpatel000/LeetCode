# 1202. Smallest String With Swaps [Medium]
# https://leetcode.com/problems/smallest-string-with-swaps 

#  You are given a string s, and an array of pairs of indices in the
#  string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the
#  string.
#  You can swap the characters at any pair of indices in the given pairs any number
#  of times.
#  Return the lexicographically smallest string that s can be changed to after
#  using the swaps.
#  Example 1:
#  Input: s = "dcab", pairs = [[0,3],[1,2]]
#  Output: "bacd"
#  Explaination:
#  Swap s[0] and s[3], s = "bcad"
#  Swap s[1] and s[2], s = "bacd"
#  Example 2:
#  Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
#  Output: "abcd"
#  Explaination:
#  Swap s[0] and s[3], s = "bcad"
#  Swap s[0] and s[2], s = "acbd"
#  Swap s[1] and s[2], s = "abcd"
#  Example 3:
#  Input: s = "cba", pairs = [[0,1],[1,2]]
#  Output: "abc"
#  Explaination:
#  Swap s[0] and s[1], s = "bca"
#  Swap s[1] and s[2], s = "bac"
#  Swap s[0] and s[1], s = "abc"
#  Constraints:
#  1 <= s.length <= 10^5
#  0 <= pairs.length <= 10^5
#  0 <= pairs[i][0], pairs[i][1] < s.length
#  s only contains lower case English letters.

###############################################################################
###############################################################################

from typing import List
import test_suite as ts

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # print(f'{s=}')
        # print(f'{pairs=}')
        if len(s) < 2 or len(pairs) == 0:
            return s

        rN = range(len(s))
        idx_to_group = list(rN)

        groups = { k:{k} for k in rN }
        # groups = dict()
        
        for a,b in pairs:
            ga, gb = idx_to_group[a], idx_to_group[b]
            m = min(ga, gb)
            idx_to_group[a] = idx_to_group[b] = m
            gm = groups.get(ga, set()) | groups.get(gb, set())
            for g_ in gm:
                idx_to_group[g_] = m

            groups.pop(ga, None)
            groups.pop(gb, None)
            groups[m] = gm

        # print(groups)
        # print(idx_to_group)


        sorted_group_str = {
            G:sorted([ s[i] for i in I ])
            for G,I in groups.items()
        }
        # print(sorted_group_str)
        res = [
            sorted_group_str[g].pop(0)
            for g in idx_to_group
        ]
        return ''.join(res)

'''
class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        parent = self.parent
        while parent[x] != x:
            parent[x] = x = parent[parent[x]]
        return x

    def union(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x  # lower tree goes under the higher one
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        dsu = DSU(len(s))
        for x, y in pairs:
            dsu.union(x, y)

        root = list(map(dsu.find, range(len(s))))  # root[i]: the root of i's group
        letters = defaultdict(list)  # letters[root]: the letters of its group
        for r, ch in zip(root, s):
            letters[r].append(ch)
        for chars in letters.values():
            chars.sort(reverse=True)  # the smallest letter ends on top
        return ''.join(letters[r].pop() for r in root)
'''

if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.smallestStringWithSwaps
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )


'''
dcab

0,3 bcad
1,2 bacd


'''