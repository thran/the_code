from functools import cache
from itertools import product

from core import AdventOfCode

from adventOfCode.utils import array, SmartArray, BFS


class Level(AdventOfCode):
    part_one_test_solution = 19472200
    part_two_test_solution = None

    def preprocess_input(self, lines):
        recursive = {}
        mundane = {}
        for i, line in enumerate(lines):
            if line.startswith('Room'):
                room = line[-3]
                room_size = len(lines[i + 2])
                recursive[room] = array([[c for c in l] for l in lines[i + 2 : i + 2 + room_size]])
                mundane[room] = array([[c == '#' for c in l] for l in lines[i + 3 + room_size : i + 3 + 2 * room_size]])

        return recursive, mundane

    def solve_mundane(self, room: SmartArray):

        class Search(BFS):

            def __init__(self, init_state):
                BFS.__init__(self, init_state)
                self.solutions = {}

            def get_state_hash(self, state):
                return state[0]

            def next_states(self, state):
                position, steps = state
                for delta in room.direct_neighbors_deltas:
                    new_position = room.change_position(position, delta)
                    if room.is_valid_position(new_position) and not room[new_position]:
                        yield new_position, steps + 1

            def end_condition(self, state) -> bool:
                (r, c), steps = state
                if steps == 1:
                    return False
                if r == 0:
                    self.solutions['T', c] = steps
                elif r == room.shape[0] - 1:
                    self.solutions['B', c] = steps
                elif c == 0:
                    self.solutions['L', r] = steps
                elif c == room.shape[1] - 1:
                    self.solutions['R', r] = steps
                return False

        solutions = {}
        door_position = room.shape[0] // 2
        for side, position in [
            ('L', (door_position, 0)),
            ('R', (door_position, room.shape[1] - 1)),
            ('T', (0, door_position)),
            ('B', (room.shape[0] - 1, door_position)),
        ]:
            search = Search([(position, 1)])
            search.run()
            if search.solutions:
                solutions[side, door_position] = search.solutions
        return solutions

    def solve_recursive(self, room: SmartArray, subrooms: dict[str, dict], size):
        room_size = room.shape[0]

        class Search(BFS):

            def __init__(self, init_state):
                BFS.__init__(self, init_state)
                self.solutions = {}

            def get_state_hash(self, state):
                room_position, (side, position), steps = state
                return room_position, side, position

            def next_states(self, state):
                (r, c), (side, position), steps = state
                subroom = subrooms[room[r, c]]
                for (new_side, new_position), distance in subroom.get((side, position), {}).items():
                    new_distance = steps + distance
                    if new_side == 'T':
                        if r == 0:
                            self.solutions['T', c * size + position] = new_distance
                        else:
                            yield (r - 1, c), ('B', new_position), new_distance
                    if new_side == 'B':
                        if r == room_size - 1:
                            self.solutions['B', c * size + position] = new_distance
                        else:
                            yield (r + 1, c), ('T', new_position), new_distance
                    if new_side == 'L':
                        if c == 0:
                            self.solutions['L', r * size + position] = new_distance
                        else:
                            yield (r, c - 1), ('R', new_position), new_distance
                    if new_side == 'R':
                        if c == room_size - 1:
                            self.solutions['R', r * size + position] = new_distance
                        else:
                            yield (r, c + 1), ('L', new_position), new_distance

        room_positions = list(range(room_size))
        solutions = {}
        for side, (rs, cs) in [
            ('L', (room_positions, [0])),
            ('R', (room_positions, [room_size - 1])),
            ('T', ([0], room_positions)),
            ('B', ([room_size - 1], room_positions)),
        ]:
            for r, c in product(rs, cs):
                for solution_side, position in subrooms[room[r, c]]:
                    if solution_side != side:
                        continue
                    search = Search([((r, c), (side, position), 0)])
                    search.run()
                    global_position = (r if side in 'LR' else c) * size + position
                    if search.solutions:
                        solutions[side, global_position] = search.solutions

        return solutions

    def part_one(self, recursive, mundane) -> int:
        @cache
        def solutions(room_name, recursion):
            if recursion == -1:
                return self.solve_mundane(mundane[room_name])
            subrooms = {name: solutions(name, recursion - 1) for name in recursive}
            size = recursive[room_name].shape[0]
            results = self.solve_recursive(recursive[room_name], subrooms, size ** (recursion + 1))
            return results

        distances = []
        for start, ends in solutions('T', 8).items():
            for end, distance in ends.items():
                if start[0] == 'L' and end[0] == 'R':
                    distances.append(distance - 1)
        return min(distances)

    def part_two(self, recursive, mundane) -> int: ...


if __name__ == '__main__':
    Level().run()
