# 2097. Valid Arrangement of Pairs [Hard]
# https://leetcode.com/problems/valid-arrangement-of-pairs 

#  You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti,
#  endi]. An arrangement of pairs is valid if for every index i where 1 <= i <
#  pairs.length, we have endi-1 == starti.
#  Return any valid arrangement of pairs.
#  Note: The inputs will be generated such that there exists a valid arrangement of
#  pairs.
#  Example 1:
#  Input: pairs = [[5,1],[4,5],[11,9],[9,4]]
#  Output: [[11,9],[9,4],[4,5],[5,1]]
#  Explanation:
#  This is a valid arrangement since endi-1 always equals starti.
#  end0 = 9 == 9 = start1
#  end1 = 4 == 4 = start2
#  end2 = 5 == 5 = start3
#  Example 2:
#  Input: pairs = [[1,3],[3,2],[2,1]]
#  Output: [[1,3],[3,2],[2,1]]
#  Explanation:
#  This is a valid arrangement since endi-1 always equals starti.
#  end0 = 3 == 3 = start1
#  end1 = 2 == 2 = start2
#  The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.
#  Example 3:
#  Input: pairs = [[1,2],[1,3],[2,1]]
#  Output: [[1,2],[2,1],[1,3]]
#  Explanation:
#  This is a valid arrangement since endi-1 always equals starti.
#  end0 = 2 == 2 = start1
#  end1 = 1 == 1 = start2
#  Constraints:
#  1 <= pairs.length <= 10^5
#  pairs[i].length == 2
#  0 <= starti, endi <= 10^9
#  starti != endi
#  No two pairs are exactly the same.
#  There exists a valid arrangement of pairs.

###############################################################################
###############################################################################

from typing import List
import test_suite as ts
# import igraph as ig

class Solution:
    # These are directed edges of a graph and the solution just wants one valid
    # Eulerian path. The constraints impose that a path fully exists.

    # can't use igraph or networkx (LeetCode doesn't allow it)
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = dict()
        in_deg = dict()
        out_deg = dict()

        # adjacency list and in/out degrees
        for u, v in pairs:
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, [])

            out_deg[u] = out_deg.get(u, 0) + 1
            in_deg[v] = in_deg.get(v, 0) + 1
            in_deg.setdefault(u, 0)
            out_deg.setdefault(v, 0)

        if not adj: return list()

        # select a starting vertex
        start = None
        for v in adj:
            if out_deg[v] - in_deg[v] == 1:
                start = v
                break
        if start is None:
            start = next(v for v in adj if out_deg[v] > 0)

        # process
        stack = [start]
        path = []

        while stack:
            u = stack[-1]
            if adj[u]:
                v = adj[u].pop()
                stack.append(v)
            else:
                path.append(stack.pop())

        path = path[::-1]
        return [ [a,b] for a,b in zip(path[:-1], path[1:]) ]

        
if __name__ == '__main__':
    print('\n'*10)
    

    sol = Solution()

    test_funcs = [
        sol.validArrangement
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )