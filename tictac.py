import tkinter as tk

def create_widget(parent, widget_type, **options):
    return widget_type(parent, **options)

#each player's name entries
def updateNamesAndScores(name_label, score_label, name, score):
    name_label.config(text=f"{name}")
    score_label.config(text=f"{name}'s Score: {score}")

root = create_widget(None, tk.Tk)
root.geometry('500x300')
root.title("Tic Tac Toe")

def win(player, turn):
    global p1_score_label
    global p2_score_label
    global p1_score
    global p2_score
    if turn: #player 1 won
        p1_score += 1
        p1_score_label.config(text=f"{player}'s Score: {p1_score}")
    else: # player 2 won
        p2_score += 1
        p2_score_label.config(text=f"{player}'s Score: {p2_score}")

def reset():
    global buttons
    global grid
    global rows
    global cols
    global diag
    global anti_diag
    
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="")

    grid = [["", "", ""], ["", "", ""], ["", "", ""]]
    rows = [0,0,0]
    cols = [0,0,0]
    diag = 0
    anti_diag = 0

def grid_click(r, c, p1Name, p2Name):
    global turn
    global turn_label
    global turn_counter
    global buttons
    global grid

    global rows
    global cols
    global diag
    global anti_diag

    value = 0
    current_player=""
    next_player=""
    if turn: #if player 1 turn
        current_player=p1Name
        next_player=p2Name
        buttons[r][c].config(text="X")
        grid[r][c] = "X"
        value = 1
    else:
        current_player=p2Name
        next_player=p1Name
        buttons[r][c].config(text="O")
        grid[r][c] = "O"
        value = -1

    rows[r] += value
    cols[c] += value
    if r == c:
        diag += value
    elif r + c == 2:
        anti_diag += value
    turn_counter += 1

    if (abs(rows[r]) == 3 or
        abs(cols[c]) == 3 or
        abs(diag) == 3 or
        abs(anti_diag) == 3):
        win(current_player, turn)
        reset()
    elif turn_counter == 9:
        reset()
    

    turn_label.config(text=f"Turn: {next_player}")
    turn = not turn
    


##############create the names frame:
names = create_widget(root, tk.Frame, width=200, height=100, bd=3, relief=tk.RIDGE)
names.pack(padx=20, pady=20, anchor="nw")

#Each players names:
p1_name_label = create_widget(names, tk.Label, text="Player 1 Name:", bg="white")
p1_name_label.grid(row=0, column=0,padx=5, pady=5)
p2_name_label = create_widget(names, tk.Label, text="Player 2 Name:", bg="white")
p2_name_label.grid(row=1, column=0,padx=5, pady=5)


    
p1_entry = create_widget(names, tk.Entry, text="Player 1", width=20, bg="white")
p1_entry.grid(row=0, column=1, padx=5, pady=5)
p2_entry = create_widget(names, tk.Entry, text="Player 2", width=20, bg="white")
p2_entry.grid(row=1, column=1, padx=5, pady=5)

#each player's button to change their name:
p1_button = create_widget(names, tk.Button, text="Update Name")
p1_button.grid(row=0, column=2, padx=5, pady=5)
p2_button = create_widget(names, tk.Button, text="Update Name")
p2_button.grid(row=1, column=2, padx=5, pady=5)


##################create scores frame:

scores = create_widget(root, tk.Frame, width=200, height=100, bd=3, relief=tk.RIDGE)
scores.pack(padx=20, pady=20, anchor="nw")

p1_score_label = create_widget(scores, tk.Label, text=f"{p1_entry.get()}'s Score: 0", bg="white")
p1_score_label.grid(row=0, column=0, padx=5, pady=5)
p2_score_label = create_widget(scores, tk.Label, text=f"{p2_entry.get()}'s Score: 0", bg="white")
p2_score_label.grid(row=0, column=1, padx=5, pady=5)

turn_label = create_widget(scores, tk.Label, text="Player 1 Starts")
turn_label.grid(row=1, column=0, padx=5, pady=5)

#################create the tic tac toe grid:

buttons = [[0,0,0],[0,0,0],[0,0,0]] # will hold reference to each button
grid = [["","",""], ["","",""], ["","",""]] #holds values of each grid cell

grid_frame=create_widget(root, tk.Frame, width=200, height=200, bd=3, relief=tk.RIDGE)
grid_frame.pack(padx=20, pady=20, anchor="nw")

for i in range(3):
    for j in range(3):
        button = create_widget(grid_frame, tk.Button)
        button.grid(row=i, column=j, padx=5, pady=5)
        buttons[i][j] = button


##################add behaviours:

p1_score=0
p2_score=0
p1_button.config(command=lambda: updateNamesAndScores(p1_name_label, p1_score_label, p1_entry.get(), p1_score))
p2_button.config(command=lambda: updateNamesAndScores(p2_name_label, p2_score_label, p2_entry.get(), p2_score))

rows = [0,0,0]
cols = [0,0,0]
diag = 0 #top left to bottom right
anti_diag = 0 #top right to bottom left

turn = True #True means player 1's turn, false means player 2's turn
turn_counter = 0
for i in range(3):
    for j in range(3):
        buttons[i][j].config(command=lambda r=i, c=j: grid_click(r, c, p1_entry.get(), p2_entry.get()))

root.mainloop()
