from math import prod


def parse_counts(filename: str) -> dict[str, int]:
    """
    Parse the provided file into occurrence counts
    """
    counts = {}
    with open(filename, 'r') as file:
        for line in file:
            id = line.strip()
            counts[id] = counts.get(id, 0) + 1

    return counts


def part1(counts: dict[str, int]) -> float:
    """
    Multiply together the 3 most common values
    """
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    result = prod([int(id) for id, count in sorted_counts[:3]])

    return result


def part2(counts: dict[str, int]) -> float:
    """
    Multiply together the 3 least common values
    """
    sorted_counts = sorted(counts.items(), key=lambda x: x[1])

    result = prod([int(id) for id, count in sorted_counts[:3]])

    return result


if __name__ == '__main__':
    occurrence_counts = parse_counts('data/day1.txt')

    print(f'part 1: {part1(counts=occurrence_counts)}')
    print(f'part 2: {part2(counts=occurrence_counts)}')
