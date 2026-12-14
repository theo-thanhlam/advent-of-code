from collections import deque

def solution(mazes:[[str]]) -> int:
    directions = [
        (-1,0),
        (1,0),
        (0,-1),
        (0,1)
    ]
    total = 1

   
    
    def solveMaze(maze:[str]) -> int:
        ROWS,COLS = len(maze), len(maze[0])
        
        
        def bfs(robotX, robotY):
            queue = deque([(robotX,robotY,0)])
            visited = [[False]*COLS for _ in range(ROWS)]
            visited[robotX][robotY] = True
            while queue:
                r,c,d = queue.popleft()
                for dr,dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or maze[nr][nc] == "#" or visited[nr][nc]:
                        continue
                    if maze[nr][nc] == "S":
                        return d + 1
                    if maze[nr][nc] == ".":
                        visited[nr][nc] = True
                        queue.append((nr,nc,d+1))   
            return -1         
        distances = []
        for r in range(ROWS):
            for c in range(COLS):
                if maze[r][c] == "@":
                    distances.append(bfs(r,c))
        return sum(distances)
    
    for maze in mazes:
        total *= solveMaze(maze)
        
    return total
    


with open("input.txt", "r") as file:
    mazes = []
    maze = []

    for line in file:
        line = line.strip()

        if not line:  # Empty line separates mazes
            if maze:
                mazes.append(maze)
                maze = []
        else:
            maze.append(line)

    # Append the last maze
    if maze:
        mazes.append(maze)


print(solution(mazes))