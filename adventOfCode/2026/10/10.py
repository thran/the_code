from itertools import count
from math import prod

from core import AdventOfCode
from adventOfCode.utils import array, SmartArray, BFS, PrioritySearch


class Level(AdventOfCode):
    part_one_test_solution = 48384
    part_two_test_solution = 21 * 16 * 34

    def preprocess_input(self, lines):
        mazes = []
        rows, robots, shelters = [], [], []
        offset = 0
        for r, line in enumerate(lines):
            if not line:
                mazes.append((array(rows), robots, shelters))
                rows, robots, shelters = [], [], []
                offset = r + 1
                continue
            rows.append(row := [])
            for c, char in enumerate(line):
                row.append(char == '#')
                if char == '@':
                    robots.append((r - offset, c))
                if char == 'S':
                    shelters.append((r - offset, c))

        mazes.append((array(rows), robots, shelters))
        return mazes

    def solve(self, maze: SmartArray, robots, shelters):

        class RobotSolve(BFS):
            def __init__(self, shelters, init_states):
                super().__init__(init_states)
                self.shelters = shelters
                return

            def get_state_hash(self, state):
                position, instructions = state
                return position

            def next_states(self, state):
                position, instructions = state
                for delta in maze.direct_neighbors_deltas:
                    new_position = maze.change_position(position, delta)
                    if not maze[new_position]:
                        yield new_position, instructions + [delta]

            def end_condition(self, state) -> bool:
                position, instructions = state
                in_shelter = position in shelters
                if in_shelter:
                    self.solution = instructions
                return in_shelter

        solutions = []
        for robot in robots:
            solver = RobotSolve(shelters, [(robot, [])])
            solver.run()
            solutions.append(solver.solution)
        return sum(map(len, solutions))

    def part_one(self, mazes) -> int:
        solutions = []
        for maze, robots, shelters in mazes:
            solutions.append(self.solve(maze, robots, shelters))

        return prod(solutions)

    def solve_group(self, maze: SmartArray, robots, shelters):

        distances = {shelter: 0 for shelter in shelters}
        current = set(distances)
        distance = 0
        while current:
            next = set()
            distance += 1
            for position in current:
                for delta in maze.direct_neighbors_deltas:
                    new_position = maze.change_position(position, delta)
                    if not maze[new_position] and new_position not in distances:
                        next.add(new_position)
                        distances[new_position] = distance
            current = next

        class RobotSolve(PrioritySearch):
            def __init__(self, shelters, init_states):
                super().__init__(init_states)
                self.shelters = shelters
                self.solution = None
                return

            def get_state_hash(self, state):
                min_solution, positions, instructions = state
                return positions

            def next_states(self, state):
                min_solution, positions, instructions = state
                for delta in maze.direct_neighbors_deltas:
                    new_positions = []
                    for position in positions:
                        new_position = maze.change_position(position, delta)
                        new_positions.append(position if maze[new_position] else new_position)
                    yield instructions + 1 + max(distances[p] for p in new_positions), tuple(
                        new_positions
                    ), instructions + 1

            def end_condition(self, state) -> bool:
                min_solution, positions, instructions = state
                in_shelters = all(position in shelters for position in positions)
                if in_shelters:
                    self.solution = instructions
                return in_shelters

        solver = RobotSolve(shelters, [(0, tuple(robots), 0)])
        solver.run()
        return solver.solution

    def part_two(self, mazes) -> int:
        solutions = []
        for maze, robots, shelters in mazes:
            solutions.append(self.solve_group(maze, robots, shelters))

        return prod(solutions)


if __name__ == '__main__':
    Level().run()
