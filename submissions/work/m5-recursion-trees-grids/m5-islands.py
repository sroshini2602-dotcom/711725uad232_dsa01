from collections import deque

def num_islands(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    count = 0

    for r in range(rows):
        for c in range(cols):

            # Check whether the cell is land
            if grid[r][c] == "1":

                count += 1

                queue = deque()
                queue.append((r, c))

                # Mark as visited
                grid[r][c] = "0"

                while queue:
                    x, y = queue.popleft()

                    # Check up, down, left and right
                    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

                    for dx, dy in directions:
                        nx = x + dx
                        ny = y + dy

                        if (0 <= nx < rows and
                            0 <= ny < cols and
                            grid[nx][ny] == "1"):

                            grid[nx][ny] = "0"
                            queue.append((nx, ny))

    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]

print(num_islands(grid))