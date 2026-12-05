from itertools import product

from core import AdventOfCode
from adventOfCode.utils import DFS


class MicrowaveSearch(DFS):

    def __init__(self, operations, init_states):
        super().__init__(init_states)
        self.operations = operations

    def next_states(self, state):
        for operation in self.operations:
            new_state = operation(state)
            if new_state >= 10000:
                continue
            yield new_state


class Level(AdventOfCode):
    part_one_test_solution = 4268
    part_two_test_solution = 35332647

    def preprocess_input(self, lines):
        operations = []
        for button in lines[0].split():
            button = button[1:-1]
            if button == 'oct':
                operations.append(lambda n: int(oct(n)[2:]))
            elif button == 'bksp':
                operations.append(lambda n: 0 if n < 10 else int(str(n)[:-1]))
            elif button[0] == '*':
                operations.append(lambda n, m=int(button[1:]): n * m)
            elif button[0] == '/':
                operations.append(lambda n, m=int(button[1:]): n // m)
            elif '->' in button:
                a, b = button.replace('->', '#').split('#')
                operations.append(lambda n, a=a, b=b: int(str(n).replace(a, b)))
            else:
                operations.append(lambda n, m=int(button): n * 10 + m)

        return operations

    def part_one(self, operations) -> int:
        numbers = set()
        for ops in product(operations, repeat=3):
            number = 0
            for op in ops:
                number = op(number)
            numbers.add(number)
        return sum(numbers)

    def part_two(self, operations) -> int:
        search = MicrowaveSearch(operations, [0])
        search.run()
        return sum(search.visited_states)


if __name__ == '__main__':
    Level().run()
