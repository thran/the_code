from collections import Counter

from numpy.ma import product

from core import AdventOfCode


class Level(AdventOfCode):
    part_one_test_solution = 186276
    part_two_test_solution = 193050

    def preprocess_input(self, lines):
        return list(map(int, lines))

    def part_one(self, ids: list[int]) -> int:
        return product([i for i, _ in Counter(ids).most_common(3)])

    def part_two(self, ids) -> int:
        return product([i for i, _ in Counter(ids).most_common()[:-4:-1]])


if __name__ == '__main__':
    Level().run()
