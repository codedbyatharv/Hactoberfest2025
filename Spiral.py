def spiral_text(text, n):
    """Return an NxN grid with the text written in a spiral."""
    if not text:
        return [[" " for _ in range(n)] for _ in range(n)]

    grid = [[" " for _ in range(n)] for _ in range(n)]
    dirs = [(0,1), (1,0), (0,-1), (-1,0)]  # right, down, left, up
    dir_idx = 0
    r, c = 0, 0
    left, right, top, bottom = 0, n-1, 0, n-1
    text_idx = 0

    for _ in range(n*n):
        grid[r][c] = text[text_idx % len(text)]
        text_idx += 1

        # move
        dr, dc = dirs[dir_idx]
        nr, nc = r + dr, c + dc

        # check boundaries
        if not (top <= nr <= bottom and left <= nc <= right) or grid[nr][nc] != " ":
            dir_idx = (dir_idx + 1) % 4
            dr, dc = dirs[dir_idx]
            nr, nc = r + dr, c + dc

        r, c = nr, nc

    return grid


def print_spiral(grid):
    for row in grid:
        print(" ".join(row))


def main():
    print("🌪️ Hacktoberfest 2025 Spiral Text Generator 🌪️")
    text = input("Enter your text (no spaces recommended): ").strip().upper()
    try:
        n = int(input("Enter spiral size (e.g., 5, 7, 9): "))
        if n < 2:
            print("Size too small — must be >= 2.")
            return
        grid = spiral_text(text, n)
        print("\n✨ Your Spiral ✨")
        print_spiral(grid)
    except ValueError:
        print("Invalid number for size!")


if __name__ == "__main__":
    main()
