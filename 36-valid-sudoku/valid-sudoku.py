class Solution(object):
    def isValidSudoku(self, board):
        for i in range(9):
            ist = ["."]*9
            for el in board[i]:
                if el != "." and board[i].count(el) != 1:     
                   return False
            for j in range(9):
                ist[j] = board[j][i]
            for el in ist:
                if el != "." and ist.count(el) != 1:
                    return False
        for i in range(3):
            ind = 0
            ist = ["."]*9
            iind = ["."]*9
            iiird = ["."]*9
            for j in range(3*i,3*(i+1)):
                for k in range(3):
                    ist[ind] = board[j][k]
                    iind[ind] = board[j][k+3]
                    iiird[ind] = board[j][k+6]
                    ind += 1
            for j in range(8):
                if ist[j] != "." and ist.count(ist[j]) != 1:
                    return False
                if iind[j] != "." and iind.count(iind[j]) != 1:
                    return False
                if iiird[j] != "." and iiird.count(iiird[j]) != 1:
                    return False
        return True