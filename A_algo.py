import heapq

# Heuristic (Manhattan Distance)
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_cost = {start: 0}

    while open_list:
        current = heapq.heappop(open_list)[1]

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

        x, y = current

        neighbors = [(x+1,y), (x-1,y), (x,y+1), (x,y-1)]

        for nx, ny in neighbors:
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                new_g = g_cost[current] + 1

                if (nx, ny) not in g_cost or new_g < g_cost[(nx, ny)]:
                    g_cost[(nx, ny)] = new_g
                    f_cost = new_g + heuristic((nx, ny), goal)

                    heapq.heappush(open_list, (f_cost, (nx, ny)))
                    came_from[(nx, ny)] = current

    return None


def main():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print("Enter grid (0 = free, 1 = obstacle):")
    grid = []
    for i in range(rows):
        row = list(map(int, input().split()))
        grid.append(row)

    start = tuple(map(int, input("Enter start position (row col): ").split()))
    goal = tuple(map(int, input("Enter goal position (row col): ").split()))

    path = astar(grid, start, goal)

    print("\nShortest Path:")
    if path:
        for p in path:
            print(p, end=" ")
    else:
        print("No path found")


if __name__ == "__main__":
    main()