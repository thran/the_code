import math

from core import AdventOfCode


class Level(AdventOfCode):
    part_one_test_solution = 'dceacbed'
    part_two_test_solution = 'edebcaac'

    def preprocess_input(self, lines):
        return lines[0].split()[-1], int(lines[1].split()[-1]), int(lines[2].split()[-1])

    def part_one(self, seed, start, size) -> str:
        def get_letter(position):
            if position <= len(seed):
                return seed[position - 1]
            relative_position = position - len(seed)
            step = math.ceil(math.sqrt(2 * relative_position + 1 / 4) - 1 / 2)
            position_in_step = relative_position - (step * (step - 1)) // 2
            return get_letter(step + (step - position_in_step))

        return ''.join([get_letter(position) for position in range(start, start + size)])

    def part_two(self, seed, start, size) -> str:
        return self.part_one(seed, start + 10**14, size)


if __name__ == '__main__':
    Level().run()
