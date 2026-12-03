def parse_grid(filename: str) -> list[list[int]]:
    """
    Parse the input into 2d grid
    """
    grid = []
    with open(filename, 'r') as file:
        for line in file:
            grid.append(list(line.strip()))

    return grid


def find_letter_coords(grid: list[list[str]], letter: str) -> list[tuple[int, int]]:
    """
    Find the coordinates of all occurrences of the letter
    """
    coords = []
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == letter:
                coords.append((row, col))

    return coords


def find_neighbors(coords: list[tuple[int, int]]) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    """
    Group coordinates by x and y coordinate keys
    """
    row_neighbors, col_neighbors = {}, {}
    for row, col in coords:
        if row in row_neighbors:
            row_neighbors[row].append(col)
        else:
            row_neighbors[row] = [col]
        if col in col_neighbors:
            col_neighbors[col].append(row)
        else:
            col_neighbors[col] = [row]

    return row_neighbors, col_neighbors


def count_squares(top_left_corner: tuple[int, int],
                  row_neighbors: dict[int, list[int]],
                  col_neighbors: dict[int, list[int]],
                  coords: list[tuple[int, int]]) -> int:
    """
    Count all possible squares starting from the provided top-left corner
    """
    row, col = top_left_corner
    total_squares = 0
    for row_neighbor_col in row_neighbors[row]:
        for col_neighbor_row in col_neighbors[col]:
            row_diff = col_neighbor_row - row
            col_diff = row_neighbor_col - col
            if row_diff == col_diff and (col_neighbor_row, row_neighbor_col) in coords:
                total_squares += 1

    return total_squares


def part1(grid: list[list[str]]) -> int:
    """
    Count total boxes in the grid (no rotations)
    """
    trees = sorted(find_letter_coords(grid=grid, letter='#'))  # start from top left corner of grid
    row_neighbors, col_neighbors = find_neighbors(coords=trees)

    total_squares = 0
    for tree in trees:
        row, col = tree
        row_neighbors[row].remove(col)  # skip double counts + counting itself
        col_neighbors[col].remove(row)  # skip double counts + counting itself
        total_squares += count_squares(top_left_corner=tree,
                                       row_neighbors=row_neighbors,
                                       col_neighbors=col_neighbors,
                                       coords=trees)

    return total_squares


def count_rotated_squares(top_left_corner: tuple[int, int],
                          coords: list[tuple[int, int]]) -> int:
    """
    Count all possible squares starting from the provided top-left corner
    """
    row, col = top_left_corner
    total_squares = 0
    for top_right_corner in coords:
        top_right_corner_row, top_right_corner_col = top_right_corner
        top_right_corner_row_diff = top_right_corner_row - row
        top_right_corner_col_diff = top_right_corner_col - col
        bottom_right_corner_row = top_right_corner_row + top_right_corner_col_diff
        bottom_right_corner_col = top_right_corner_col - top_right_corner_row_diff
        bottom_right_corner = bottom_right_corner_row, bottom_right_corner_col
        bottom_left_corner_row = bottom_right_corner_row - top_right_corner_row_diff
        bottom_left_corner_col = bottom_right_corner_col - top_right_corner_col_diff
        bottom_left_corner = bottom_left_corner_row, bottom_left_corner_col
        if (bottom_right_corner in coords and bottom_left_corner in coords):
            total_squares += 1

    return total_squares


def part2(grid: list[list[str]]) -> int:
    """
    Count total boxes in the grid (allowing rotations)
    """
    trees = sorted(find_letter_coords(grid=grid, letter='#'))  # start from top left corner of grid

    total_squares = 0
    while trees:
        tree = trees.pop(0)  # skip double counts + counting itself
        total_squares += count_rotated_squares(top_left_corner=tree,
                                               coords=trees)

    return total_squares


if __name__ == '__main__':
    parsed_grid = parse_grid('data/day3.txt')

    part_1 = part1(grid=parsed_grid)
    print(f'part 1: {part_1}')

    part_2 = part2(grid=parsed_grid)
    print(f'part 2: {part_2}')
