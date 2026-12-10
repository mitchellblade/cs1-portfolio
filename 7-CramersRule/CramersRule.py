#CramersRule.py


"""This program takes three lists of 4 integers from a user and uses them to
make a 3x3 martix. The program stores the matrix and results in three unique
determinants."""


def det3(matrix):
    det = matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix [2][1]) - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0]) + (matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0]))
    return det



print("This program uses Cramer's Rule to solve a linear system.") 
print("Enter each of 3 linear equations as four integers seperated by space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4 \n")    
row00, row01, row02, b1 = input("Enter equation 1:").split()
row10, row11, row12, b2 = input("Enter equation 2:").split()
row20, row21, row22, b3 = input("Enter equation 3:").split()
print()

row00 = float(row00)
row01 = float(row01)
row02 = float(row02)
row10 = float(row10)
row11 = float(row11)
row12 = float(row12)
row20 = float(row20)
row21 = float(row21)
row22 = float(row22)
b1 = float(b1)
b2 = float(b2)
b3 = float(b3)


matrixa = [[row00, row01, row02],
          [row10, row11, row12],
          [row20, row21, row22]]

matrixx = [[b1, row01, row02],
          [b2, row11, row12],
          [b3, row21, row22]]

matrixy = [[row00, b1, row02],
          [row10, b2, row12],
          [row20, b3, row22]]

matrixz = [[row00, row01, b1],
          [row10, row11, b2],
          [row20, row21, b3]]

determ = det3(matrixa)
if determ == 0:
    print("The system does not have a unique solution because the determinant is 0.")
else:
    x = det3(matrixx) / determ
    y = det3(matrixy) / determ
    z = det3(matrixz) / determ
    print(f"The system has unique solution ({x}, {y}, {z})")