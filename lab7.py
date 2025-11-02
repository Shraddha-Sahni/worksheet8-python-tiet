#project1
# def print_board(board):
#     for i in range(0, 9, 3):
#         print(board[i] + "|" + board[i+1] + "|" + board[i+2])
#     print()

# def check_winner(board, player):
#     win_combinations = [
#         [0,1,2], [3,4,5], [6,7,8],
#         [0,3,6], [1,4,7], [2,5,8],
#         [0,4,8], [2,4,6]
#     ]
#     for combo in win_combinations:
#         if all(board[i] == player for i in combo):
#             return True
#     return False

# def check_tie(board):
#     return all(cell != " " for cell in board)

# def get_player_input(player, board):
#     while True:
#         pos = input(f"Player {player}, choose a position (1-9): ")
#         if pos.isdigit():
#             pos = int(pos) - 1
#             if 0 <= pos <= 8 and board[pos] == " ":
#                 return pos
#         print("Invalid input. Try again.")

# def play_game():
#     board = [" "] * 9
#     current_player = "X"
#     print("Welcome to Tic-Tac-Toe!")
#     print_board(board)
#     while True:
#         pos = get_player_input(current_player, board)
#         board[pos] = current_player
#         print_board(board)
#         if check_winner(board, current_player):
#             print(f"Player {current_player} wins!")
#             break
#         if check_tie(board):
#             print("It's a tie!")
#             break
#         current_player = "O" if current_player == "X" else "X"
#     replay = input("Play again? (y/n): ")
#     if replay.lower() == "y":
#         play_game()

# play_game()

#project2
# tasks = []

# def add_task():
#     task = input("Enter a new task: ")
#     tasks.append(task)

# def view_tasks():
#     if not tasks:
#         print("No tasks available.")
#     else:
#         for i, task in enumerate(tasks):
#             print(f"{i}: {task}")

# def delete_task():
#     index = input("Enter the index of the task to delete: ")
#     if index.isdigit():
#         index = int(index)
#         if 0 <= index < len(tasks):
#             tasks.pop(index)
#         else:
#             print("Invalid index.")
#     else:
#         print("Invalid input.")

# def todo_app():
#     while True:
#         print("\nOptions: add / view / delete / exit")
#         choice = input("Choose an option: ").lower()
#         if choice == "add":
#             add_task()
#         elif choice == "view":
#             view_tasks()
#         elif choice == "delete":
#             delete_task()
#         elif choice == "exit":
#             break
#         else:
#             print("Invalid option.")

# todo_app()


#project3
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import heapq

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, goal):
    rows, cols = grid.shape
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            neighbor = (current[0]+dx, current[1]+dy)
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols:
                if grid[neighbor] == 1:
                    continue
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
    return None

def visualize(grid, path, start, goal):
    plt.imshow(grid, cmap="gray")
    for point in path:
        plt.plot(point[1], point[0], "ro")
    plt.plot(start[1], start[0], "go")
    plt.plot(goal[1], goal[0], "bo")
    plt.show()

def robot_path_planner():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    grid = np.zeros((rows, cols), dtype=int)
    obs_count = int(input("Enter number of obstacles: "))
    for _ in range(obs_count):
        r, c = map(int, input("Enter obstacle position (row col): ").split())
        grid[r][c] = 1
    start = tuple(map(int, input("Enter start position (row col): ").split()))
    goal = tuple(map(int, input("Enter goal position (row col): ").split()))
    print("Initial Grid:")
    print(pd.DataFrame(grid))
    path = astar(grid, start, goal)
    if path:
        print("Path found.")
        visualize(grid, path, start, goal)
    else:
        print("No valid path found.")
    print("Final Grid:")
    print(pd.DataFrame(grid))

robot_path_planner()