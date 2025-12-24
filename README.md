Python Programming (URA302) – Worksheet 7b
Minor Project (Lab Assignment)
Instructor: Dr. Rohit Kumar Singla
Department of Mechanical Engineering, TIET Patiala

✅ Project 1: Tic-Tac-Toe Game in Python
Objective:
Develop a two-player Tic-Tac-Toe game in Python to reinforce concepts of control flow, functions, lists, input validation, and game logic.
Instructions:
- Create the Tic-Tac-Toe board:
- Use a list of 9 elements (initialized with empty spaces) to represent the 3x3 grid.
- Write a function print_board() to display the current state of the board.
- Handle Player Input:
- Write a function that asks the current player to choose a position (1–9).
- Validate that the input is a number between 1 and 9 and that the position is not already taken.
- Game Logic:
- Implement a function to check if a player has won using these combinations:
- Rows: [0,1,2], [3,4,5], [6,7,8]
- Columns: [0,3,6], [1,4,7], [2,5,8]
- Diagonals: [0,4,8], [2,4,6]
- Implement a function to check if the game ends in a tie.
- Switch Turns:
- Alternate between Player X and Player O after each valid move.
- Determine the End of the Game:
- After each move, check for a win or tie.
- Display a congratulatory message or a draw message accordingly.
- Replay Option:
- Prompt the players to play again or exit after the game ends.
Required Functions:
- print_board(board)
- check_winner(board, player)
- check_tie(board)
- get_player_input(player, board)
- play_game()
Submission:
Submit your Python file as tic_tac_toe.py with proper comments explaining each section.

✅ Project 2: To-Do List Application
Objective:
Create a command-line To-Do list app that allows users to add, view, and delete tasks using Python.
Functionalities to Implement:
- Add Task (add_task)
- Function to add a new task (string) to a list.
- View Tasks (view_tasks)
- Display all current tasks with their index numbers.
- Delete Task (delete_task)
- Delete a task based on its index.
- Handle invalid index input with an error message.
- Exit the Program
- Provide an option to exit the application.

✅ Project 3: Robot Path Planning Application
Objective:
Simulate a robot navigating a grid using the A* pathfinding algorithm to find the shortest path from start to destination while avoiding obstacles.
Instructions:
- Environment Representation:
- Use a 2D NumPy array.
- 0 = free space, 1 = obstacle.
- User Input:
- Grid size (rows, columns)
- Number and positions of obstacles
- Start and destination coordinates
- Pathfinding Algorithm:
- Implement A* algorithm using:
- g: distance from start to current
- h: Manhattan distance to goal
- f = g + h
- Display message if no path is found.
- Visualization:
- Use matplotlib to show:
- Obstacles (black)
- Path (red)
- Start (green)
- Destination (blue)
- Data Management:
- Use pandas to display grid data before and after pathfinding.
- Bonus:
- Allow retrying with different inputs without restarting the program.
