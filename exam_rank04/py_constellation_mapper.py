def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    space = [['.'] * dim for _ in range(dim)]

    for section, star in stars:
        if 0 <= section < dim and 0 <= star < dim:
            space[section][star] = '*'

    return ["".join(dot) for dot in space]

if __name__ == "__main__":
    print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))  # Expected: ['*..', '.*.', '..*']
    print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))  # Expected: ['.*.', '***', '.*.']
    print(constellation_mapper([], 2))  # Expected: ['..', '..']
    print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))  # Expected: ['*.', '.*']
    print(constellation_mapper([(0, 0), (5, 5)], 3))  # Expected: ['*..', '...', '...']
    print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))  # Expected: ['...', '***', '...']
