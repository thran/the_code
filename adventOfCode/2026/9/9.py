from copy import deepcopy

from adventOfCode.utils import DFS
from core import AdventOfCode


class Level(AdventOfCode):
    part_one_test_solution = 1853455
    # part_one_test_solution = 290521
    part_two_test_solution = 2663193
    # part_two_test_solution = 662985

    ELEMENTS = {
        'all': set('<>v^'),
        '#': set(''),
        '|': set('v^'),
        '-': set('<>'),
        'J': set('<^'),
        '7': set('<v'),
        'L': set('>^'),
        'F': set('>v'),
    }
    DIRECTIONS = {
        '^': (-1, 0),
        '>': (0, 1),
        'v': (1, 0),
        '<': (0, -1),
    }
    OPPOSITES = {
        '>': '<',
        '<': '>',
        '^': 'v',
        'v': '^',
    }
    SCORES = {
        '|': 2,
        '-': 3,
        'J': 13,
        '7': 7,
        'L': 11,
        'F': 5,
    }

    def preprocess_input(self, lines):
        elements = {}
        grid = []
        for r, line in enumerate(lines):
            grid.append(row := [])
            for c, char in enumerate(line):
                row.append({'>': None, '<': None, '^': None, 'v': None} if char == '.' else char)
                if char != '.':
                    elements[(r, c)] = char
                else:
                    if r == 0:
                        row[-1]['^'] = False
                    if r == len(lines) - 1:
                        row[-1]['v'] = False
                    if c == 0:
                        row[-1]['<'] = False
                    if c == len(lines[0]) - 1:
                        row[-1]['>'] = False

        return grid, elements

    def print_grid(self, grid):
        for r, row in enumerate(grid):
            for c, element in enumerate(row):
                if isinstance(element, str):
                    print(element, end='')
                else:
                    print('.', end='')
            print()
        print()

    def fill_grid(self, grid, elements, init_corners=False):
        target_length = len(grid[0]) * len(grid) - sum(int(e == '#') for row in grid for e in row)

        def check_circle(r, c, element):
            cr, cc, direction = r, c, list(self.ELEMENTS[element])[0]
            length = 0
            for d in self.ELEMENTS[element]:
                dr, dc = self.DIRECTIONS[d]
                if isinstance(grid[r + dr][c + dc], dict):
                    return False
            while True:
                dr, dc = self.DIRECTIONS[direction]
                cr, cc = cr + dr, cc + dc
                length += 1
                if r == cr and c == cc:
                    return length < target_length

                new_element = grid[cr][cc]
                if isinstance(new_element, str) and new_element in self.SCORES:
                    direction = list(self.ELEMENTS[new_element] - {self.OPPOSITES[direction]})[0]
                else:
                    return False

        def check_position(r, c):
            if isinstance(grid[r][c], str) or (r, c) in elements:
                return
            positives = {d for d, v in grid[r][c].items() if v is True}
            negatives = {d for d, v in grid[r][c].items() if v is False}

            if len(negatives) == 2:
                positives = self.ELEMENTS['all'] - negatives

            if len(positives) == 2:
                for wire, directions in self.ELEMENTS.items():
                    if directions == positives:
                        if not check_circle(r, c, wire):
                            return place_element(r, c, wire)
                        return False
            return True

        new_elements = {}

        def place_element(r, c, element):
            grid[r][c] = element
            new_elements[(r, c)] = element
            results = []
            for direction, (dr, dc) in self.DIRECTIONS.items():
                r_new, c_new = r + dr, c + dc
                if 0 <= r_new < len(grid) and 0 <= c_new < len(grid[0]) and isinstance(grid[r_new][c_new], dict):
                    grid[r_new][c_new][self.OPPOSITES[direction]] = direction in self.ELEMENTS[element]
                    results.append(check_position(r_new, c_new))
            return all(results)

        for (r, c), element in dict(elements).items():
            if element in self.SCORES and check_circle(r, c, element):
                return False
            if not place_element(r, c, element):
                return False

        if init_corners:
            check_position(0, 0)
            check_position(0, len(grid[0]) - 1)
            check_position(len(grid) - 1, 0)
            check_position(len(grid) - 1, len(grid[0]) - 1)

        return new_elements

    def score_grid(self, grid):
        score = 0
        for r, row in enumerate(grid):
            for c, element in enumerate(row):
                if isinstance(element, str) and element in self.SCORES:
                    score += self.SCORES[element] * (1 + r + 1000 * c)
        return score

    def part_one(self, grid, elements) -> int:
        self.fill_grid(grid, elements, init_corners=True)
        return self.score_grid(grid)

    class WireSearch(DFS):

        def __init__(self, grid, level):

            self.level: Level = level

            to_solve = set()
            for r, row in enumerate(grid):
                for c, element in enumerate(row):
                    if isinstance(element, dict):
                        to_solve.add((r, c))

            super().__init__([(grid, to_solve, {})])

        def get_state_hash(self, state):
            return tuple(sorted(state[1])) + tuple(sorted(state[2].items()))

        def next_states(self, state):
            grid, to_solve, solved = state
            r, c = sorted(to_solve)[0]
            conditions = grid[r][c]
            for wire, directions in self.level.ELEMENTS.items():
                if len(directions) != 2:
                    continue
                if len({d for d, c in conditions.items() if c is True} - directions) > 0:
                    continue
                d1, d2 = list(directions)

                if conditions[d1] is False or conditions[d2] is False:
                    continue
                g = deepcopy(grid)
                new_solved = self.level.fill_grid(g, {(r, c): wire})
                if new_solved is False:
                    continue
                rest = to_solve - set(new_solved)
                yield g, rest, solved | new_solved

        def end_condition(self, state) -> bool:
            if len(state[1]) == 0:
                self.solution = state[0]
                return True
            return False

    def part_two(self, grid, elements) -> int:
        self.fill_grid(grid, elements, init_corners=True)
        # self.print_grid(grid)
        search = self.WireSearch(grid, self)
        search.run()
        # self.print_grid(search.solution)
        return self.score_grid(search.solution)


if __name__ == '__main__':
    Level().run()

# 8009366109 ^
