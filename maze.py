import random
from collections import deque

def generate_maze(seed=42, size=15):
    random.seed(seed)
    maze = [[0] * size for _ in range(size)]

    
    for row in range(size):
        for col in range(size):
            if (row, col) == (0, 0) or (row, col) == (size-1, size-1):
                continue
            if random.random() <= 0.3:
                maze[row][col] = 1
    
    return maze

def bfs(maze, start, goal):
    frontier = deque([start])
    explored = set()

    path_tracer = {
        start: None
    }

    while frontier:
        current_node = frontier.popleft()
        explored.add(current_node)

        if current_node == goal:
            path_list = []
            current = goal

            while current is not None:
                path_list.append(current)
                current = path_tracer[current]

        row, col = current_node
        
        neighbours = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
        
        for neighbour_row, neighbour_col in neighbours:
            if (neighbour_row >= 0 and 
                neighbour_row < len(maze) and 
                neighbour_col >= 0 and 
                neighbour_col < len(maze[0]) and 
                maze[neighbour_row][neighbour_col] == 0 and 
                (neighbour_row, neighbour_col) not in explored):

                frontier.append((neighbour_row, neighbour_col))
                path_tracer[(neighbour_row, neighbour_col)] = current_node
    return None




