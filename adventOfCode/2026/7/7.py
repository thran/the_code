from collections import defaultdict

from matplotlib import pyplot as plt

from core import AdventOfCode
import networkx as nx

from parse import parse


class Level(AdventOfCode):
    part_one_test_solution = '10185,13797'
    part_two_test_solution = '0,0'

    def preprocess_input(self, lines):
        instructions = {
            'at': {},
            'from': defaultdict(list),
            'between': defaultdict(list),
            'along': defaultdict(list),
            'behind': defaultdict(list),
        }
        for line in lines:
            if 'is at' in line:
                result = parse('{point} is at {x:d},{y:d}', line)
                instructions['at'][result['point']] = (result['x'], result['y'])
            elif 'from' in line:
                result = parse('{point} is {x:d},{y:d} from {origin}', line)
                instructions['from'][result['origin']].append((result['x'], result['y'], result['point']))
                instructions['from'][result['point']].append((-result['x'], -result['y'], result['origin']))
            elif 'between' in line:
                result = parse('{point} is between {a} and {b}', line)
                instructions['between'][result['a']].append((result['b'], result['point']))
                instructions['between'][result['b']].append((result['a'], result['point']))
                instructions['along'][result['a']].append((result['point'], result['b']))
                instructions['along'][result['b']].append((result['point'], result['a']))
                instructions['behind'][result['point']].append((result['a'], result['b']))
                instructions['behind'][result['point']].append((result['b'], result['a']))
            else:
                assert False
        return instructions

    def solve(self, instructions):
        points = {}
        superpositions = set()

        def add_superposition(point_a, point_b, x, y):
            if (point_a, point_b) in superpositions:
                return
            superpositions.add((point_a, point_b))
            for b, p in instructions['between'][point_a]:
                if b == point_b and p not in points:
                    assert int(x) == x and int(y) == y
                    add_point(p, int(x), int(y))

            for dx, dy, new_point in instructions['from'][point_a]:
                add_superposition(new_point, point_b, x + dx / 2, y + dy / 2)
            for dx, dy, new_point in instructions['from'][point_b]:
                add_superposition(point_a, new_point, x + dx / 2, y + dy / 2)

        def add_point(point: str, x: int, y: int):
            points[point] = (x, y)
            for dx, dy, new_point in instructions['from'][point]:
                if new_point not in points:
                    add_point(new_point, x + dx, y + dy)
            for point_b, new_point in instructions['between'][point]:
                if point_b in points and new_point not in points:
                    xb, yb = points[point_b]
                    add_point(new_point, (x + xb) // 2, (y + yb) // 2)
            for point_b, new_point in instructions['along'][point]:
                if point_b in points and new_point not in points:
                    xb, yb = points[point_b]
                    add_point(new_point, 2 * xb - x, 2 * yb - y)
            for point_b, new_point in instructions['behind'][point]:
                add_superposition(point_b, new_point, x, y)
                if point_b in points and new_point not in points:
                    xb, yb = points[point_b]
                    add_point(new_point, 2 * x - xb, 2 * y - yb)

        for point, (x, y) in instructions['at'].items():
            add_point(point, x, y)
        return points

    def part_one(self, instructions, goal='SHOVEL') -> str:
        shovel = self.solve(instructions)[goal]
        return f'{shovel[0]},{shovel[1]}'

    def part_two(self, instructions) -> str:
        pairs = {}
        for direction in ['between', 'along', 'behind']:
            for p, other in instructions[direction].items():
                for point_b, new_point in other:
                    if (p, point_b) in pairs:
                        instructions['from'][pairs[(p, point_b)]].append((0, 0, new_point))
                        instructions['from'][new_point].append((0, 0, pairs[(p, point_b)]))
                    else:
                        pairs[(p, point_b)] = new_point

        shovel = self.solve(instructions)['X']
        return f'{shovel[0]},{shovel[1]}'


if __name__ == '__main__':
    Level().run()
