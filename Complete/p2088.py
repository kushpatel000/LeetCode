# 2088. Count Fertile Pyramids in a Land [Hard]
# https://leetcode.com/problems/count-fertile-pyramids-in-a-land 

#  A farmer has a rectangular grid of land with m rows and n columns that can be
#  divided into unit cells. Each cell is either fertile (represented by a 1) or
#  barren (represented by a 0). All cells outside the grid are considered barren.
#  A pyramidal plot of land can be defined as a set of cells with the following
#  criteria:
#  The number of cells in the set has to be greater than 1 and all cells must be
#  fertile.
#  The apex of a pyramid is the topmost cell of the pyramid. The height of a
#  pyramid is the number of rows it covers. Let (r, c) be the apex of the pyramid,
#  and its height be h. Then, the plot comprises of cells (i, j) where r <= i <= r
#  + h - 1 and c - (i - r) <= j <= c + (i - r).
#  An inverse pyramidal plot of land can be defined as a set of cells with similar
#  criteria:
#  The number of cells in the set has to be greater than 1 and all cells must be
#  fertile.
#  The apex of an inverse pyramid is the bottommost cell of the inverse pyramid.
#  The height of an inverse pyramid is the number of rows it covers. Let (r, c) be
#  the apex of the pyramid, and its height be h. Then, the plot comprises of cells
#  (i, j) where r - h + 1 <= i <= r and c - (r - i) <= j <= c + (r - i).
#  Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are
#  shown below. Black cells indicate fertile cells.
#  Given a 0-indexed m x n binary matrix grid representing the farmland, return the
#  total number of pyramidal and inverse pyramidal plots that can be found in grid.
#  Example 1:
#  Input: grid = [[0,1,1,0],[1,1,1,1]]
#  Output: 2
#  Explanation: The 2 possible pyramidal plots are shown in blue and red
#  respectively.
#  There are no inverse pyramidal plots in this grid.
#  Hence total number of pyramidal and inverse pyramidal plots is 2 + 0 = 2.
#  Example 2:
#  Input: grid = [[1,1,1],[1,1,1]]
#  Output: 2
#  Explanation: The pyramidal plot is shown in blue, and the inverse pyramidal plot
#  is shown in red.
#  Hence the total number of plots is 1 + 1 = 2.
#  Example 3:
#  Input: grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
#  Output: 13
#  Explanation: There are 7 pyramidal plots, 3 of which are shown in the 2nd and
#  3rd figures.
#  There are 6 inverse pyramidal plots, 2 of which are shown in the last figure.
#  The total number of plots is 7 + 6 = 13.
#  Constraints:
#  m == grid.length
#  n == grid[i].length
#  1 <= m, n <= 1000
#  1 <= m * n <= 10^5
#  grid[i][j] is either 0 or 1.

###############################################################################
###############################################################################

from typing import List
import test_suite as ts

def matrix_print(m, n):
    print(n)
    for row in m:
        print(row)
    print()

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        R,C = len(grid), len(grid[0])
        print(f'{R=}, {C=}')

        matrix_print(grid, "grid")

        dp_f = [[0]*C for _ in range(R)]

        for r in range(R-2, -1, -1):
            for c in range(1, C-1):
                if grid[r][c] and all(grid[r+1][c-1:c+2]):
                    dp_f[r][c] = 1 + min(dp_f[r+1][c-1:c+2])
    
        dp_r = [[0]*C for _ in range(R)]

        for r in range(1, R):
            for c in range(1, C-1):
                if grid[r][c] and all(grid[r-1][c-1:c+2]):
                    dp_r[r][c] = 1 + min(dp_r[r-1][c-1:c+2])
    

        matrix_print(dp_f, 'Forward')
        matrix_print(dp_r, 'Reverse')

        fwd = sum(map(sum,dp_f))
        rev = sum(map(sum,dp_r))
        print(f'Forward: {fwd:2d}')
        print(f'Reverse: {rev:2d}')
        print(f'Total:   {fwd + rev:2d}')

        return fwd+rev


if __name__ == '__main__':
    print('\n'*10)


    sol = Solution()

    test_funcs = [
        sol.countPyramids
    ]

    test_cases = ts.load_test_cases(__file__)

    ts.test_all(
        test_cases,
        test_funcs,
        # check_thresh = 1e-5,
        display = True,
        test_only = True
    )