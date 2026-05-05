import random
import time
import os


def create_grid(rows, cols):
    return [[random.choice([0, 1]) for _ in range(cols)] for _ in range(rows)]


def draw_grid(grid):
    os.system("cls" if os.name == "nt" else "clear")
    for row in grid:
        print("".join(["O" if cell else "." for cell in row]))


def count_neighbors(grid, r, c, rows, cols):
    alive_count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0:
                continue
            neighbor_r, neighbor_c = r + i, c + j
            if 0 <= neighbor_r < rows and 0 <= neighbor_c < cols:
                alive_count += grid[neighbor_r][neighbor_c]
    return alive_count


def next_generation(grid, rows, cols):
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c, rows, cols)

            if grid[r][c] == 1:
                if neighbors == 2 or neighbors == 3:
                    new_grid[r][c] = 1
                else:
                    new_grid[r][c] = 0  # Umiera
            else:
                if neighbors == 3:
                    new_grid[r][c] = 1

    return new_grid


def main():
    ROWS, COLS = 20, 40
    current_grid = create_grid(ROWS, COLS)

    try:
        while True:
            draw_grid(current_grid)
            current_grid = next_generation(current_grid, ROWS, COLS)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nGra zatrzymana.")


if __name__ == "__main__":
    main()
