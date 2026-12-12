import SudokuSolver
import tkinter as tk


#Function to reset sudoku
def reset(_: tk.Event):
  '''Function to clear sudoku'''
  for row in range(9):
    for column in range(9):
      (cells[row][column])["text"] = " "   #Make cell blank

#Define function to handle change in values of cell
def change_number(event: tk.Event):
  '''Function to be bound to each sudoku cell- loops through values of a cell'''
  cell = event.widget   #Get button pressed from event
  value = cell["text"]   #Get value of cell
  if value==" ":   #If cell is blank
    cell["text"] = str(1)   #Set value of cell to 1
  elif int(value)==9:
    cell["text"] = " "   #Reset value to empty 
  else:
    cell["text"] = str(int(value)+1)   #Increment value

#Function to solve sudoku
def solve(_: tk.Event):
  '''Function to get sudoku position and solve it'''

  #Get sudoku position
  sudoku = []  #Initialize blank sudoku position
  for row_index in range(9):
    row = []   #Empty list to hold row elements
    for column_index in range(9):
      value = (cells[row_index][column_index])["text"]    #Get value from cell button
      if value==" ":
        value = 0  #Blank square
      else:
        value = int(value)
      row.append(value)   #Append value to row
    sudoku.append(row)

  #Solve position
  a = SudokuSolver.solve(sudoku)   #Solve sudoku
  if a==0:   #Unsolvable position
    return
  for row_index in range(9):
    for column_index in range(9):
      (cells[row_index][column_index])["text"] = str(sudoku[row_index][column_index])   #Show solution of cell

def reset_cell(event: tk.Event):
  cell = event.widget  #Get cell object
  cell["text"] = " "  #Set cell to blank

root = tk.Tk()  #Make root object

#Setup title bar
root.title("Sudoku Solver")  #Set title of window
root.state("zoomed")   #Set size to fullscreen
sudoku_logo = tk.PhotoImage(file="SudokuLogo.png")   #Make logo image object
root.iconphoto(False, sudoku_logo)   #Set window icon to logo

#Make input frame
sudoku_input_frame = tk.Frame(root, bg="white smoke", cursor="X_cursor", relief="ridge", highlightbackground="gray5", highlightthickness=8)
sudoku_input_frame.grid(row=1, column=1, padx=30, pady=15)
sudoku_input_frame.grid_propagate(True)   #Allow frame to change size based on widgets in it

#Make a single pixel image for button sizing
pixel = tk.PhotoImage(width=1, height=1)


#Make buttons for each cell
cells = []  #Empty list to hold all cells
for row in range(1, 10):  #For each row
  cell_row = []   #Empty list to hold row of cells
  for column in range(1, 10):  #For each column
    cell = tk.Button(sudoku_input_frame, text=" ", image=pixel, width=76, height=76, relief="solid", borderwidth=2, compound="center", font=("Arial", 50, "bold"))  #Make cell button, stacks any text over image, uses image to get correct button size, solid border
    cell.bind("<Button-1>", change_number)  #Runs change_number on  left_clicking button, passes cell to change_number by default
    cell.bind("<Button-3>", reset_cell)   #Right click cell to reset
    cell_row.append(cell)
  cells.append(cell_row)

#Add buttons to frame
for row in range(9):
  for column in range(9):
    cells[row][column].grid(row=row+2, column=column+2)



#Make 'solve' frame
solve_frame = tk.Frame(root, height=100, width=100, cursor="hand1", relief="solid", highlightbackground="black", highlightthickness=2)
solve_frame.grid(row=1, column=2, padx=100)
solve_frame.grid_propagate(True)  #Makes size based on contained widgets

#Make 'solve' button
solve_button = tk.Button(solve_frame, text="Solve", font=("Arial", 40, ""), image=pixel, height=100, width=250, bg="aquamarine", compound="center", activebackground="aquamarine2")
solve_button.bind("<Button-1>", solve)  #Left click to solve
solve_button.bind("<Button-3>", reset)  #Right click to reset
solve_button.pack()   #Place button


#Display root window
root.mainloop()