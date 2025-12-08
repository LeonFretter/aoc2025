from enum import Enum
from functools import reduce
import operator

class Tile(Enum):
    Space = 1
    Splitter = 2
    Start = 3
    Beam = 4

class Field:
    def __init__(self, lines: list[str]):
        self.tiles: list[list[Tile]] = []
        for line in lines:
            tile_line: list[Tile] = []
            
            for tile in line:
                if tile == '.':
                    tile_line.append(Tile.Space)
                elif tile == '^':
                    tile_line.append(Tile.Splitter)
                elif tile == 'S':
                    tile_line.append(Tile.Start)
            self.tiles.append(tile_line)
    
    def start(self) -> tuple[int, int]:
        for y in range(self.height()):
            line = self.tiles[y]
            for x in range(self.width()):
                if self.tiles[y][x] == Tile.Start:
                    return x, y
    
    def width(self) -> int:
        return len(self.tiles[0])

    def height(self) -> int:
        return len(self.tiles)
    
class Beam:
    def __init__(self, field: Field, x: int, y: int):
        self.field = field
        self.split_count = 0
        self.subbeams = []
        self.x = x
        self.y = y
        self.active = True
        self.field.tiles[y][x] = Tile.Beam

    def countSplits(self) -> int:
        if len(self.subbeams) > 0:
            return self.split_count + reduce(operator.add, [beam.countSplits() for beam in self.subbeams])
        else:
            return self.split_count

    def update(self) -> bool:
        if not self.active:
            return True
        if len(self.subbeams) > 0:
            res = reduce(operator.mul, [beam.update() for beam in self.subbeams])
            if res == True:
                self.active = False
            return res
        else:
            if self.y == self.field.height() -1:
                self.active = False
                return True
            else:
                new_y = self.y + 1
                new_tile = self.field.tiles[new_y][self.x]
                if new_tile == Tile.Space:
                    self.y = new_y
                    self.field.tiles[self.y][self.x] = Tile.Beam
                elif new_tile == Tile.Splitter:
                    self.split_count += 1

                    x_left = self.x - 1
                    x_right = self.x + 1
                    tile_left = self.field.tiles[new_y][x_left]
                    tile_right = self.field.tiles[new_y][x_right]
                    if tile_left is Tile.Space:
                        new_beam = Beam(self.field, x_left, new_y)
                        self.subbeams.append(new_beam)
                    if tile_right is Tile.Space:
                        new_beam = Beam(self.field, x_right, new_y)
                        self.subbeams.append(new_beam)
                    if len(self.subbeams) == 0:
                        self.active = False
                        return True

                elif new_tile == Tile.Beam:
                    self.active = False
                    return True

                
                return False



# TODO: change to find splitter positions first
# so that branches are not duplicated
class SplitterTree:
    def __init__(self, field: Field, x: int, y: int):
        self.field = field
        self.x = x
        self.y = y
        self.parents: set[SplitterTree] = set()
 
        self.lhs: SplitterTree | None = None
        self.rhs: SplitterTree | None = None
        self.count = 0
    
    def connect(self, splitter_field: "list[list[SplitterTree | None]]", parent: "SplitterTree | None"):
        if parent is not None:
            self.parents.add(parent)
        next_splitter_y = self.findNextSplitter()
        if next_splitter_y is not None:
            self.lhs = splitter_field[next_splitter_y][self.x - 1]
            self.rhs = splitter_field[next_splitter_y][self.x + 1]
            self.lhs.connect(splitter_field, self)
            self.rhs.connect(splitter_field, self)

    def findNextSplitter(self) -> int | None:
        y = self.y + 1
        while y < self.field.height():
            if self.field.tiles[y][self.x] == Tile.Splitter:
                return y
            y += 1
        return None

    def findLeaves(self) -> "list[SplitterTree]":
        if self.lhs is None and self.rhs is None:
            return [self]
        else:
            return self.lhs.findLeaves() + self.rhs.findLeaves()


def splitterMap(field: Field) -> list[list[SplitterTree | None]]:
    res: list[list[SplitterTree | None]] = []
    for y in range(field.height()):
        line = []
        for x in range(field.width()):
            line.append(None)
        res.append(line)

    for y in range(field.height()):
        for x in range(field.width()):
            tile = field.tiles[y][x]
            if tile == Tile.Start:
                res[y][x] = SplitterTree(field, x, y)
            elif tile == Tile.Splitter:
                res[y][x-1] = SplitterTree(field, x-1, y)
                res[y][x+1] = SplitterTree(field, x+1, y)

    return res


def countWorlds(field: Field) -> int:
    splitter_map = splitterMap(field)
    start_x, start_y = field.start()
    root = splitter_map[start_y][start_x]
    root.connect(splitter_map, None)
    print("Connected")

    current: set[SplitterTree] = set(root.findLeaves())
    print("Leave count: ", len(current))
    for l in current:
        l.count = 1
    next: set[SplitterTree] = set()
    i = 0
    while len(current) > 0:
        i += 1
        if i % 10000 == 0:
            print("Current count", len(current))
            print("Next count", len(next))
        node = current.pop()
        
        if len(node.parents) > 0:
            for p in node.parents:
                p.count += node.count
                next.add(p)
            node.count = 0
            
        if len(current) == 0:
            current = next
            next = set()
    
    return root.count


def seekUpward(arr: list[list[int | None]], x: int, y: int) -> bool:
    val = arr[y][x]
    while y > 0:
        y -= 1
        if arr[y][x] is not None:
            # maybe start field
            if arr[y][x] == -2:
                arr[y][x] = val
                return True
            # else either splitter or -1 marked field (unreachable)
            break
        if x >= 1:
            # check left neighbor
            if arr[y][x-1] is not None and arr[y][x-1] >= 0:
                arr[y][x-1] += val
        if x < len(arr[y]) - 1:
            if arr[y][x+1] is not None and arr[y][x+1] >= 0:
            # check right neighbor
                arr[y][x+1] += val
    return False


def countWorldsEfficient(lines: list[str]) -> int:
    field = Field(lines)
    start_x, start_y = field.start()
    start_beam = Beam(field, start_x, start_y)
    while not start_beam.update():
        pass

    arr: list[list[int | None]] = []
    for y in range(len(lines)):
        line : list[int | None] = []
        for x in range(len(lines[y])):
            if lines[y][x] == '^':
                line.append(0)
            elif lines[y][x] == 'S':
                line.append(-2)
            elif field.tiles[y][x] == Tile.Beam:
                line.append(None)
            else:
                line.append(-1) # marker to stop searching
        arr.append(line)

    last_line = arr[len(arr) - 1]
    for x in range(len(last_line)):
        y = len(arr) - 1
        while y > 0:
            y -= 1
            if arr[y][x] is not None:
                # either splitter hit or on unreachable tiles
                break
            # check neighbors
            if x > 0:
                target_tile = arr[y][x-1]
                if target_tile is not None and target_tile >= 0:
                    arr[y][x-1] += 1
            if x < len(arr[y]) - 1:
                target_tile = arr[y][x+1]
                if target_tile is not None and target_tile >= 0:
                    arr[y][x+1] += 1

    for y in range(len(arr) - 2, -1, -1):
        for x in range(len(line)):
            if arr[y][x] is not None and arr[y][x] >= 0:
                # if arr[y][x] == 0:
                    
                #     arr[y][x] = 2
                if seekUpward(arr, x, y):
                    # start field reached
                    return arr[start_y][start_x]

    raise Exception("Start field not reached")

        

def partOne(lines: list[str]) -> int:
    field = Field(lines)
    start_x, start_y = field.start()
    start_beam = Beam(field, start_x, start_y)
    while not start_beam.update():
        pass

    return start_beam.countSplits()

def partTwo(lines: list[str]) -> int:
    res = countWorldsEfficient(lines)
    return res


if __name__ == "__main__":
    txt = """
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""
    lines = txt.strip().splitlines()
    res = partOne(lines)
    assert res == 21
    print("Part 1 test passed")

    with open("07.txt") as f:
        lines = f.readlines()
        res = partOne(lines)
        print("Part 1:", res)

    # part 2
    lines = txt.strip().splitlines()
    res = partTwo(lines)
    assert res == 40
    print("Part 2 test passed")

    with open("07.txt") as f:
        lines = [line.strip() for line in f.readlines()]
        res = partTwo(lines)
        print("Part 2:", res)
