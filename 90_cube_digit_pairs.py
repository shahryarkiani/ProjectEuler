from itertools import combinations
from typing import Generator


def main():
    valid_pairs = []

    assert(len(SQUARE_DIGITS) == 9)

    # pairs of cubes is always different, like cube == other_cube 
    # never works as a solution, so dividing by 2 just works

    for cube in cube_generator():
        for other_cube in cube_generator():
            if 9 in cube:
                cube.add(6)
            if 9 in other_cube:
                other_cube.add(6)
            if is_valid_pair(cube, other_cube):
                valid_pairs.append((cube, other_cube))

    print(len(valid_pairs) / 2)



SQUARE_DIGITS = [
    (0, 1),
    (0, 4),
    (0, 6), # 09, but 9 is flipped
    (1, 6),
    (2, 5),
    (3, 6),
    (4, 6), # 49, but 9 is flipped
    (6, 4),
    (8, 1),
]

def is_valid_pair(cube: set[int], other_cube: set[int]) -> bool:
    for left, right in SQUARE_DIGITS:
        works = ((left in cube and right in other_cube) or 
                 (right in cube and left in other_cube))
        if not works:
            return False
    return True

def cube_generator() -> Generator[set[int], None, None]: 
    # a cube has 6 *different* digits from 0-9
    # order of digits doesn't matter, so we use combinations
    for combination in combinations(range(10), 6):
        yield set(combination)




if __name__ == "__main__":
    main()
