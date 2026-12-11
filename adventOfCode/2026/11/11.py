from hashlib import algorithms_available

from core import AdventOfCode

from parse import parse


class Level(AdventOfCode):
    part_one_test_solution = 3545
    part_two_test_solution = 40

    def preprocess_input(self, lines):
        instructions = []
        for line in lines:
            if ' if ' in line:
                if ' + ' in line:
                    result = parse('acc = acc + {n:d} if acc {op} {c:d}', line)
                    instructions.append(
                        {'op': 'add', 'value': result['n'], 'condition': {'op': result['op'], 'value': result['c']}}
                    )
                else:
                    result = parse('acc = {n:d} - acc if acc {op} {c:d}', line)
                    instructions.append(
                        {'op': 'sub', 'value': result['n'], 'condition': {'op': result['op'], 'value': result['c']}}
                    )
            else:
                if ' + ' in line:
                    result = parse('acc = acc + {n:d}', line)
                    instructions.append({'op': 'add', 'value': result['n']})
                else:
                    result = parse('acc = {n:d} - acc', line)
                    instructions.append({'op': 'sub', 'value': result['n']})
        return instructions

    def part_one(self, instructions, accumulator=2026) -> int:
        for instruction in instructions:
            if 'condition' in instruction:
                condition = instruction['condition']
                if condition['op'] == '>' and accumulator <= condition['value']:
                    continue
                if condition['op'] == '<' and accumulator >= condition['value']:
                    continue
            if instruction['op'] == 'add':
                accumulator += instruction['value']
            elif instruction['op'] == 'sub':
                accumulator = instruction['value'] - accumulator
        return accumulator

    def part_two(self, instructions, accumulator=2026) -> int:
        def merge_intervals(ints):
            current = None
            new_ints = []
            for a, b in sorted(ints):
                if current is None:
                    current = (a, b)
                    continue
                if current[1] >= a - 1:
                    current = current[0], b
                else:
                    new_ints.append(current)
                    current = (a, b)

            new_ints.append(current)
            return new_ints

        intervals = [(accumulator, accumulator)]
        for i, instruction in enumerate(instructions[::-1]):
            if 'condition' in instruction:
                condition = instruction['condition']
                new_intervals = []
                for a, b in intervals:
                    if instruction['op'] == 'add':
                        ca, cb = a - instruction['value'], b - instruction['value']
                    elif instruction['op'] == 'sub':
                        ca, cb = instruction['value'] - b, instruction['value'] - a
                    else:
                        assert False
                    value = condition['value']
                    if condition['op'] == '>':
                        if cb > value:
                            new_intervals.append((max(ca, value + 1), cb))
                        if a <= value:
                            new_intervals.append((a, min(b, value)))
                    if condition['op'] == '<':
                        if ca < value:
                            new_intervals.append((ca, min(cb, value - 1)))
                        if b >= value:
                            new_intervals.append((max(a, value), b))
                intervals = merge_intervals(new_intervals)
            else:
                if instruction['op'] == 'add':
                    intervals = [(a - instruction['value'], b - instruction['value']) for a, b in intervals]
                elif instruction['op'] == 'sub':
                    intervals = [(instruction['value'] - b, instruction['value'] - a) for a, b in intervals]

        return sum([b - a + 1 for a, b in intervals])


if __name__ == '__main__':
    Level().run()
