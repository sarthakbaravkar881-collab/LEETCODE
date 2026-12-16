class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        # r=len(grid)
        # c=len(grid[0])
        # count=0
        # for i in range (r):
        #     for j in range(c):
        #         if grid[i][j]<0:
        #             count+=1
        # return count
        n=len(grid[0])
        total=0
        for row in grid:
            l=0
            r=n-1
            first_neg=n
            while l<=r:
                mid=(l+r)//2
                if row[mid]<0:
                    first_neg=mid
                    r=mid-1
                else:
                    l=mid+1
            total+=n-first_neg
        return total