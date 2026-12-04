from core import AdventOfCode


class Level(AdventOfCode):
    part_one_test_solution = 31
    part_two_test_solution = 16

    def preprocess_input(self, lines):
        return lines

    def get_instruction(self, code: str) -> str:
        for length in range(1, len(code) + 1):
            instruction = ['?'] * length
            for i, color in enumerate(code):
                if color == '?':
                    continue
                position = i % length
                if instruction[position] == '?':
                    instruction[position] = color
                elif instruction[position] == color:
                    continue
                else:
                    break
            else:
                return ''.join(instruction)
        else:
            assert False, f'No instruction found for {code}'

    def part_one(self, codes) -> int:
        instructions = []
        for code in codes:
            instructions.append(self.get_instruction(code))
        return sum(map(len, instructions))

    def part_two(self, codes) -> int:
        return len(self.get_instruction(''.join(codes)))


if __name__ == '__main__':
    Level().run()
