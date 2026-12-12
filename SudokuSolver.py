'''
Program to find the solution to any sudoku
'''

def get_boxes(sudoku: list[list[int]]) -> list[list[int]]:
  '''Returns elements of a given box in a sudoku'''
  boxes = []
  boxes.append([sudoku[row][column] for column in range(3) for row in range(3)])  #Add first box to list of boxes
  boxes.append([sudoku[row][column+3] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row][column+6] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row+3][column] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row+3][column+3] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row+3][column+6] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row+6][column] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row+6][column+3] for column in range(3) for row in range(3)])
  boxes.append([sudoku[row+6][column+6] for column in range(3) for row in range(3)])
  return boxes

def solved(sudoku: list[list[int]]) -> bool:
  '''Checks if a sudoku position is solved- returns 0 if not, returns 1 if it is'''
  solved = [1, 2, 3, 4, 5, 6, 7, 8, 9]  #Solved row/column/box
  for row in sudoku:
    if sorted(row)!=solved:  #If row is not solved
      return 0
    
  for column_index in range(9):
    column = [row[column_index] for row in sudoku]  #Get column
    if sorted(column)!=solved:  #If column is not solved
      return 0
    
  boxes = get_boxes(sudoku)  #Get list of boxes
  for box in boxes:
    if sorted(box)!=solved:  #If box is not solved
      return 0
  return 1   #The sudoku is solved
 
def valid(sudoku: list[list[int]]) -> bool:
  '''Checks if a given sudoku position is valid- return 0 if it isn't, 1 if it is'''
  solved = {1, 2, 3, 4, 5, 6, 7, 8, 9}  #Solved row/column/box

  for row in sudoku:
    row = [i for i in row if i!=0]  #Remove 0s from row
    if len(row)!=len(set(row)):  #If row has duplicate elements
      return 0
    row = set(row)
    if not row.issubset(solved):  #If row has numbers from 1-9
      return 0

  for column_index in range(9):
    column = [row[column_index] for row in sudoku]
    column = [i for i in column if i!=0]  #Remove 0s from column
    if len(column)!=len(set(column)):  #If column has duplicate elements
      return 0
    column = set(column)
    if not column.issubset(solved):  #If column has numbers from 1-9
      return 0

  boxes = get_boxes(sudoku)
  for box in boxes:
    box = [i for i in box if i!=0]  #Remove 0s from box
    if len(box)!=len(set(box)):  #If box has duplicate elements
      return 0
    box = set(box)
    if not box.issubset(solved):  #If box has numbers from 1-9
      return 0
  return 1

def solve(sudoku: list[list[int]]) -> bool:
  '''Solves a given sudoku position and modifies it in place, returns 0 if it is unsolvable and 1 if it is solvable'''
  for row_index in range(9):
    for column_index in range(9):
      if sudoku[row_index][column_index]==0:   #If cell is blank
        for i in range(1, 10):   #Loop through every possible value
          sudoku[row_index][column_index] = i
          if valid(sudoku):
            if solve(sudoku):
              return sudoku
          sudoku[row_index][column_index] = 0  #Reset if value is wrong
        return False  #No number fits the cell
  return True

if __name__=="__main__":
  sudoku = [
  [8, 4, 0, 2, 0, 0, 3, 0, 0],
  [6, 5, 0, 0, 9, 7, 0, 1, 0],
  [0, 0, 1, 4, 0, 0, 0, 9, 5],
  [9, 0, 0, 0, 2, 8, 4, 0, 0],
  [0, 3, 0, 0, 0, 0, 0, 6, 0],
  [0, 0, 2, 7, 5, 0, 0, 0, 9],
  [3, 7, 0, 0, 0, 4, 9, 0, 0],
  [0, 8, 0, 1, 6, 0, 0, 3, 7],
  [0, 0, 5, 0, 0, 2, 0, 4, 8]
]   #Sudoku board- empty squares are 0
  solved_sudoku = solve(sudoku)
  if solved_sudoku==0:
    print("Sudoku position is unsolvable!")
  else:
    for row in solved_sudoku:
      print(*row)  #Unpack and print each element of the row
  input()