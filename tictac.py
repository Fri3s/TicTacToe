#

import tkinter as tk

state = {
    "turn": True,
    "p1_name": "",
    "p2_name": "",
    "p1_score": 0,
    "p2_score": 0,
    "turn_counter": 0,
    "rows": [0, 0, 0],
    "cols": [0, 0, 0],
    "diag": 0,
    "anti_diag": 0
}


def updateNamesAndScores(name, player):
    if name == "": #dont update name if nothing is entered
        return 0

    p1_name=p1_entry.get()
    p2_name=p2_entry.get()
    if player == 1:
            p1_score_label.config(text=f"{p1_name}'s Score: {state['p1_score']}")
    else:
        p2_score_label.config(text=f"{p2_name}'s Score: {state['p2_score']}")

    #update names in the states list so later can acccess the correct values without .get()
    state["p1_name"] = p1_name 
    state["p2_name"] = p2_name

    if turn_label.cget("text") == "Player 1 Starts":
        turn_label.config(text=f"{p1_entry.get()} Starts")

def win():
    turn = state["turn"]
    if turn: #player 1 won
        state["p1_score"] += 1
        p1_score_label.config(text=f"{state['p1_name']}'s Score: {state['p1_score']}")
    else: # player 2 won
        state["p2_score"] += 1
        p2_score_label.config(text=f"{state['p2_name']}'s Score: {state['p2_score']}")

def reset():
    state["turn"] = True
    state["turn_counter"] = 0
    state["rows"] = [0,0,0]
    state["cols"] = [0,0,0]
    state["diag"] = 0
    state["anti_diag"] = 0
    
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="")
            buttons[i][j].config(state=tk.NORMAL)


def grid_click(r, c):

    p1_name = state["p1_name"]
    p2_name = state["p2_name"]
    turn = state["turn"] #True is player 1, false is player 2

    value = 0
    current_player=""
    next_player=""
    if turn: #if player 1 turn
        current_player=p1_name
        next_player=p2_name
        buttons[r][c].config(text="X")
        #"grid[r][c]" = "X"
        value = 1
    else:
        current_player=p2_name
        next_player=p1_name
        buttons[r][c].config(text="O")
        #grid[r][c] = "O"
        value = -1
    
    buttons[r][c].config(state=tk.DISABLED)
    
    #Below is method to track the sums of each row, col, diag, and other diag
    #An X adds 1 and an O adds -1.
    #If the sum of a row, a col, diag, or anti diag is 3, that means a player won
    state["rows"][r] += value
    state["cols"][c] += value
    if r == c:
        state["diag"] += value
    if r + c == 2:
        state["anti_diag"] += value

    state["turn_counter"] += 1

    if (abs(state["rows"][r]) == 3 or
        abs(state["cols"][c]) == 3 or
        abs(state["diag"]) == 3 or
        abs(state["anti_diag"]) == 3):
        win()
        reset()
    elif state["turn_counter"] == 9:
        reset()
    

    turn_label.config(text=f"Turn: {next_player}")
    state["turn"] = not turn
    
root = tk.Tk()
root.geometry("800x500")
root.title("Tic Tac Toe")

##############create the names frame:
names = tk.Frame(root, width=200, height=100, bd=3, relief=tk.RIDGE)
names.pack(padx=20, pady=20, anchor="nw")

#Each players names:
p1_name_label = tk.Label(names, text="Player 1 Name:", bg="white")
p1_name_label.grid(row=0, column=0,padx=5, pady=5)
p2_name_label = tk.Label(names, text="Player 2 Name:", bg="white")
p2_name_label.grid(row=1, column=0,padx=5, pady=5)


    
p1_entry = tk.Entry(names, text="Player 1", width=20, bg="white")
p1_entry.grid(row=0, column=1, padx=5, pady=5)
p2_entry = tk.Entry(names, text="Player 2", width=20, bg="white")
p2_entry.grid(row=1, column=1, padx=5, pady=5)

#each player's button to change their name:
p1_button = tk.Button(names, text="Update Name")
p1_button.grid(row=0, column=2, padx=5, pady=5)
p2_button = tk.Button(names, text="Update Name")
p2_button.grid(row=1, column=2, padx=5, pady=5)


##################create scores frame:

scores = tk.Frame(root, width=200, height=100, bd=3, relief=tk.RIDGE)
scores.pack(padx=20, pady=20, anchor="nw")

p1_score_label = tk.Label(scores, text=f"{p1_entry.get()}'s Score: 0", bg="white")
p1_score_label.grid(row=0, column=0, padx=5, pady=5)
p2_score_label = tk.Label(scores, text=f"{p2_entry.get()}'s Score: 0", bg="white")
p2_score_label.grid(row=0, column=1, padx=5, pady=5)

turn_label = tk.Label(scores, text="Player 1 Starts")
turn_label.grid(row=1, column=0, padx=5, pady=5)

#################create the tic tac toe grid:

buttons = [[0,0,0],[0,0,0],[0,0,0]] # will hold reference to each button
#grid = [["","",""], ["","",""], ["","",""]] #holds values of each grid cell

grid_frame=tk.Frame(root, width=200, height=200, bd=3, relief=tk.RIDGE)
grid_frame.pack(padx=20, pady=20, anchor="nw")

for i in range(3):
    for j in range(3):
        button = tk.Button(grid_frame)
        button.grid(row=i, column=j, padx=5, pady=5)
        buttons[i][j] = button


##################add behaviours:

p1_button.config(command=lambda: updateNamesAndScores(p1_entry.get(), 1))
p2_button.config(command=lambda: updateNamesAndScores(p2_entry.get(), 2))

for i in range(3):
    for j in range(3):
        buttons[i][j].config(command=lambda r=i, c=j: grid_click(r, c))

root.mainloop()
