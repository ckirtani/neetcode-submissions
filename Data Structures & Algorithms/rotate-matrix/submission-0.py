class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n=len(matrix)
        for i in range(len(matrix)//2):
            for j in range(len(matrix[0])):
                tmp=matrix[n-1-i][j]
                matrix[n-1-i][j]=matrix[i][j]
                matrix[i][j]=tmp
        for i in range(len(matrix)):
            for j in range(i, len(matrix[0])):
                tmp=matrix[i][j]
                matrix[i][j]=matrix[j][i]
                matrix[j][i]=tmp
        