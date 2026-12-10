from itertools import count
from math import prod

from core import AdventOfCode
from adventOfCode.utils import array, SmartArray, BFS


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

        class RobotSolve(BFS):
            def __init__(self, shelters, init_states, max_length=None):
                super().__init__(init_states)
                self.shelters = shelters
                self.max_length = max_length
                self.solution = None
                return

            def get_state_hash(self, state):
                positions, instructions = state
                return positions

            def next_states(self, state):
                positions, instructions = state
                for delta in maze.direct_neighbors_deltas:
                    new_positions = []
                    for position in positions:
                        new_position = maze.change_position(position, delta)
                        new_positions.append(position if maze[new_position] else new_position)
                    if self.max_length is not None and any(
                        distances[position] + instructions > self.max_length for position in new_positions
                    ):
                        continue
                    yield tuple(new_positions), instructions + 1

            def end_condition(self, state) -> bool:
                positions, instructions = state
                in_shelters = all(position in shelters for position in positions)
                if in_shelters:
                    self.solution = instructions
                return in_shelters

        if len(robots) > 2:
            for max_length in count(max(distances[r] for r in robots)):
                solver = RobotSolve(shelters, [(tuple(robots), 0)], max_length)
                solver.run()
                if solver.solution:
                    return solver.solution
        else:
            solver = RobotSolve(shelters, [(tuple(robots), 0)])
            solver.run()
            return solver.solution

    def solve_group2(self, maze: SmartArray, robots, shelters):

        class RobotSolve(BFS):
            def __init__(self, shelters, init_states, max_length):
                super().__init__(init_states)
                self.shelters = shelters
                self.max_length = max_length
                self.solutions = set()
                return

            def get_state_hash(self, state):
                position, instructions = state
                return position, len(instructions)

            def next_states(self, state):
                position, instructions = state
                for delta in maze.direct_neighbors_deltas:
                    new_position = maze.change_position(position, delta)
                    new_position = position if maze[new_position] else new_position
                    yield new_position, tuple(instructions + (delta,))

            def end_condition(self, state) -> bool:
                position, instructions = state
                if position in shelters:
                    self.solutions.add(instructions)
                return len(instructions) > self.max_length

        def check_solution(position, instructions):
            for delta in instructions:
                new_position = maze.change_position(position, delta)
                position = position if maze[new_position] else new_position
            print(position in shelters)
            return position in shelters

        maze.print_grid()
        for length in count(1):
            solver = RobotSolve(shelters, [(robots[0], ())], length)
            solver.run()
            print(length, len(solver.solutions))
            for instructions in solver.solutions:
                if all(check_solution(robot, instructions) for robot in robots):
                    return len(instructions)

    def part_two(self, mazes) -> int:
        solutions = []
        for maze, robots, shelters in mazes:
            solutions.append(self.solve_group(maze, robots, shelters))
            # solutions.append(self.solve_group2(maze, robots, shelters))

        return prod(solutions)


if __name__ == '__main__':
    Level().run()
