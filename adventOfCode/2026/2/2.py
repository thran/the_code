from collections import Counter
from functools import cached_property

from core import AdventOfCode


class Level(AdventOfCode):
    part_one_test_solution = 37
    part_two_test_solution = 55
    pattern = 'roygbv'

    def preprocess_input(self, lines):
        return lines[0]

    @cached_property
    def distances(self) -> dict[tuple[str, str], int]:
        distances = {}
        for i1, w1 in enumerate(self.pattern):
            for i2, w2 in enumerate(self.pattern):
                distance = i2 - i1
                if distance <= 0:
                    distance += 6
                distances[w1, w2] = distance
        return distances


    def part_one(self, program) -> int:
        waypoint = 'r'
        traveled = 0
        for p in program:
            traveled += self.distances[waypoint, p]
            waypoint = p
        return traveled

    def part_two(self, program) -> int:
        return len(program) * 6 - 5


if __name__ == '__main__':
    Level().run()
2
