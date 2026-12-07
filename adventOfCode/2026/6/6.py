from collections import defaultdict

import numpy as np
from matplotlib import pyplot as plt

from core import AdventOfCode
import networkx as nx


class Level(AdventOfCode):
    part_one_test_solution = 6
    part_two_test_solution = "12,22"

    def preprocess_input(self, lines):
        connections = defaultdict(set)
        anchors = {
            1: list(map(int, lines[0].split(','))),
            2: list(map(int, lines[1].split(','))),
            3: list(map(int, lines[2].split(','))),
        }
        target = int(lines[3])
        for line in lines[4:]:
            light_form, lights_to = line.split('-')
            light_form = int(light_form)
            for light_to in lights_to.split(','):
                light_to = int(light_to)
                connections[light_form].add(light_to)
                connections[light_to].add(light_form)

        return dict(connections), anchors, target

    def part_one(self, connections: dict[int, set[int]], *args) -> int:
        lights = set()
        for light, neighbors in connections.items():
            if len(neighbors) == 2:
                lights.add(light)
        assert len(lights) == 4

        while True:
            next_lights = set()
            for light in lights:
                for neighbor in connections[light]:
                    if neighbor not in lights:
                        next_lights.add(neighbor)
            lights |= next_lights
            if len(lights) == len(connections):
                assert len(next_lights) == 1
                return list(next_lights)[0]

    def part_two(self, connections: dict[int, set[int]], anchors, target) -> str:
        corners = []
        edges = set()
        for light, neighbors in connections.items():
            if len(neighbors) == 2:
                corners.append(light)
            if len(neighbors) == 3:
                edges.add(light)
        assert len(corners) == 4

        visited = {corners[0]}
        first_row = [corners[0]]
        while True:
            end = False
            for neighbor in connections[first_row[-1]]:
                if neighbor in visited:
                    continue
                if neighbor in edges:
                    first_row.append(neighbor)
                    visited.add(neighbor)
                    break
                if neighbor in corners:
                    first_row.append(neighbor)
                    visited.add(neighbor)
                    end = True
            if end:
                break

        rows = [first_row]
        while True:
            new_row = []
            end = False
            for light in rows[-1]:
                for neighbor in connections[light]:
                    if neighbor in visited:
                        continue
                    new_row.append(neighbor)
                    visited.add(neighbor)
                    break
                else:
                    end = True
                    break
            if end:
                break
            rows.append(new_row)

        grid = np.array(rows)

        for g in [
            grid,
            np.rot90(grid),
            np.rot90(grid, 2),
            np.rot90(grid.T, 3),
            grid.T,
            np.rot90(grid.T),
            np.rot90(grid.T, 2),
            np.rot90(grid.T, 3),
        ]:
            dxs, dys = [], []
            for anchor, (x, y) in anchors.items():
                [i], [j] = np.where(g == anchor)
                dxs.append(int(x - i))
                dys.append(int(y - j))
            if len(set(dxs)) == 1 and len(set(dys)) == 1:
                [i], [j] = np.where(g == target)
                return f'{i + dxs[0]},{j + dys[0]}'


if __name__ == '__main__':
    Level().run()
