class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        l=[]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    l.append((i,j))
        queue=deque()
        queue.append(l)
        time=0
        while queue:
            
            curr_rotten=queue.popleft()
            l_new=[]
            for cell in curr_rotten:
                i, j=cell[0], cell[1]
                if i+1<len(grid) and grid[i+1][j]==1:
                    grid[i+1][j]=2
                    l_new.append((i+1, j))
                if i-1>=0 and grid[i-1][j]==1:
                    grid[i-1][j]=2
                    l_new.append((i-1, j))
                if j+1<len(grid[0]) and grid[i][j+1]==1:
                    grid[i][j+1]=2
                    l_new.append((i, j+1))
                if j-1>=0 and grid[i][j-1]==1:
                    grid[i][j-1]=2
                    l_new.append((i, j-1))
            if len(l_new)==0:
                break
            queue.append(l_new)
            time+=1
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    return -1
        return time
        



        