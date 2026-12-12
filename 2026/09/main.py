SHAPES = {
	'|': {'up', 'down'},
	'-': {'left', 'right'},
	'F': {'down', 'right'},
	'7': {'down', 'left'},
	'L': {'up', 'right'},
	'J': {'up', 'left'},
}

DIRS = {
	'up': (-1, 0),
	'down': (1, 0),
	'left': (0, -1),
	'right': (0, 1),
}


def in_bounds(grid, row, col):
	return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[row])


def populate(grid):
	total_traces = 0
	parent = {}
	size = {}
	for row in range(len(grid)):
		for col in range(len(grid[row])):
			if grid[row][col] != '#':
				total_traces += 1
				parent[(row, col)] = (row, col)
				size[(row, col)] = 1

	def find(pos):
		while parent[pos] != pos:
			parent[pos] = parent[parent[pos]]
			pos = parent[pos]
		return pos

	def union(a, b):
		root_a, root_b = find(a), find(b)
		if root_a != root_b:
			parent[root_b] = root_a
			size[root_a] += size[root_b]

	def connect_tile(row, col):
		for d in SHAPES[grid[row][col]]:
			dr, dc = DIRS[d]
			union((row, col), (row + dr, col + dc))

	def closes_small_loop(r1, c1, r2, c2):
		root1, root2 = find((r1, c1)), find((r2, c2))
		return root1 == root2 and size[root1] < total_traces

	for row in range(len(grid)):
		for col in range(len(grid[row])):
			if grid[row][col] in SHAPES:
				connect_tile(row, col)

	changed = True
	while changed:
		changed = False
		for row in range(len(grid)):
			for col in range(len(grid[row])):
				x = grid[row][col]
				if x != '.':
					continue

				must_connect = set()
				blocked = set()

				# Check above
				if not in_bounds(grid, row - 1, col) or grid[row - 1][col] in ('#', '-', 'L', 'J'):
					blocked.add('up')
				elif grid[row - 1][col] in ('|', 'F', '7'):
					must_connect.add('up')
				elif closes_small_loop(row, col, row - 1, col):
					blocked.add('up')

				# Check below
				if not in_bounds(grid, row + 1, col) or grid[row + 1][col] in ('#', '-', 'F', '7'):
					blocked.add('down')
				elif grid[row + 1][col] in ('|', 'L', 'J'):
					must_connect.add('down')
				elif closes_small_loop(row, col, row + 1, col):
					blocked.add('down')

				# Check left
				if not in_bounds(grid, row, col - 1) or grid[row][col - 1] in ('#', '|', '7', 'J'):
					blocked.add('left')
				elif grid[row][col - 1] in ('-', 'F', 'L'):
					must_connect.add('left')
				elif closes_small_loop(row, col, row, col - 1):
					blocked.add('left')

				# Check right
				if not in_bounds(grid, row, col + 1) or grid[row][col + 1] in ('#', '|', 'F', 'L'):
					blocked.add('right')
				elif grid[row][col + 1] in ('-', '7', 'J'):
					must_connect.add('right')
				elif closes_small_loop(row, col, row, col + 1):
					blocked.add('right')

				possible_shapes = []
				for shape, dirs in SHAPES.items():
					if must_connect.issubset(dirs) and blocked.isdisjoint(dirs):
						possible_shapes.append(shape)

				if len(possible_shapes) == 1:
					grid[row][col] = possible_shapes[0]
					connect_tile(row, col)
					changed = True


def main():
	with open('input.txt') as f:
		data = f.readlines()

	grid = []
	for line in data:
		parsed_line = [c for c in line.strip()]
		grid.append(parsed_line)

	populate(grid)

	print_times = {
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13,
	}

	total = 0
	for row in range(len(grid)):
		for col in range(len(grid[row])):
			shape = grid[row][col]
			if shape in print_times:
				position_factor = 1 + row + 1000 * col
				total += print_times[shape] * position_factor

	print(total)




if __name__ == '__main__':
	main()
