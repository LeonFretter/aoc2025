class Map:
    def __init__(self, lines: list[str]):
        self.grid: list[bool] = []
        self.height = len(lines)
        self.width = len(lines[0].strip())
        self.papers = []

        for y in range(self.height):
            line = lines[y]
            line = line.strip()
            if len(line) == 0:
                raise ValueError("Empty line in map")
            if len(line) != self.width:
                raise ValueError("Inconsistent line width in map")
            for x in range(self.width):
                char = line[x]
                if char not in (".", "@"):
                    raise ValueError(f"Invalid character in map: {char}")
                if char == "@":
                    self.papers.append(self.index(x, y))
                self.grid.append(char == "@")

    def index(self, x: int, y: int) -> int:
        return y * self.width + x

    def position(self, index: int) -> tuple[int, int]:
        # return (x, y)
        return (index % self.width, index // self.width)
    
    def neighbors(self, idx: int) -> list[bool]:
        x, y = self.position(idx)
        res = []
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    res.append(self.grid[self.index(nx, ny)])
        return res
    
    def count_neighbors(self, idx: int) -> int:
        return sum(self.neighbors(idx))
    
    def find_carriable_papers(self) -> list[tuple[int, int]]:
        papers = []
        for paper in self.papers:
            if self.count_neighbors(paper) < 4:
                papers.append(paper)
        
        return papers
    
    def count_carriable_papers(self) -> int:
        return len(self.find_carriable_papers())
    
    def remove_paper(self, idx: int):
        self.grid[idx] = False
        self.papers.remove(idx)

    def count_papers_two(self) -> int:
        res = 0
        while True:
            i = 0
            max_i = len(self.papers)
            found = False
            while i < max_i:
                paper = self.papers[i]
                y, x = self.position(paper)
                if self.count_neighbors(paper) < 4:
                    self.remove_paper(paper)
                    res += 1
                    found = True
                    if res % 1000 == 0:
                        print("Current count:", res)
                else:
                    i += 1
                max_i = len(self.papers)
            if not found:
                break
        return res
        
        
    
if __name__ == "__main__":
    test_str = """
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
"""

    test_map = Map(test_str.strip().splitlines())
    count = test_map.count_carriable_papers()
    assert count == 13
    print("Part 1 Test Passed")

    with open("04.txt") as f:
        input_map = Map(f.readlines())
        print("Part 1:", input_map.count_carriable_papers())

    count_two = test_map.count_papers_two()
    assert count_two == 43
    print("Part 2 Test Passed")

    print("Part 2:", input_map.count_papers_two())