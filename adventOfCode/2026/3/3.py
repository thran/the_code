from collections import defaultdict
from itertools import combinations

from core import AdventOfCode


class Level(AdventOfCode):
    part_one_test_solution = 5
    part_two_test_solution = 6

    def preprocess_input(self, lines):
        trees = set()
        for i, row in enumerate(lines):
            for j, s in enumerate(row):
                if s == '#':
                    trees.add((i, j))
        return trees

    def part_one(self, trees: set[tuple[int, int]]) -> int:
        rows = defaultdict(set)
        for r, c in trees:
            rows[r].add(c)

        count = 0
        for row1, row2 in combinations(rows, 2):
            height = row2 - row1
            columns = rows[row1] & rows[row2]
            for c in columns:
                if c + height in columns:
                    count += 1
        return count

    def part_two(self, trees: set[tuple[int, int]]) -> int:
        count = 0
        for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
            if c2 < c1 or r2 <= r1:
                continue
            dr, dc = (r2 - r1), (c2 - c1)
            rotated_dr, rotated_dc = dc, -dr
            if (r1 + rotated_dr, c1 + rotated_dc) in trees and (r2 + rotated_dr, c2 + rotated_dc) in trees:
                count += 1

        return count


if __name__ == '__main__':
    Level().run()
