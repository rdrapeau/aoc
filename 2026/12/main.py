from collections import deque

def expand(base_grid, rooms, should_recurse):
	new_grid = [[''] * len(base_grid) * 5 for _ in range(len(base_grid) * 5)]

	for row in range(len(base_grid)):
		for col in range(len(base_grid[row])):
			entry = base_grid[row][col]
			room = rooms[entry][0] if should_recurse else rooms[entry][1]

			for dr in range(len(room)):
				for dc in range(len(room[dr])):
					to_place = room[dr][dc]
					new_grid[row * 5 + dr][col * 5 + dc] = to_place

	return new_grid


def search(grid, start, end):
	queue = deque([(start, 0)])
	seen = set()

	while len(queue) > 0:
		cur, steps = queue.popleft()

		if cur == end:
			return steps

		for neighbor in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
			new_r = cur[0] + neighbor[0]
			new_c = cur[1] + neighbor[1]

			if new_r >= 0 and new_c >= 0 and new_r < len(grid) and new_c < len(grid[new_r]) and grid[new_r][new_c] == '.' and (new_r, new_c) not in seen:
				seen.add((new_r, new_c))
				queue.append(((new_r, new_c), steps + 1))

	return None


def main():
	with open('small_input.txt') as f:
		data = f.read().split('\n\n\n')

	rooms = {}
	for entry in data:
		parsed_entry = entry.split('\n\n')
		label = parsed_entry[0][6:-2]
		recursive = parsed_entry[1].split('\n')
		mundane = parsed_entry[2].split('\n')
		rooms[label] = (recursive, mundane)

	paths = {}
	for room in rooms:
		mundane = rooms[room][1]
		directions = {
			'top': (0, len(mundane) // 2),
			'bottom': (len(mundane) - 1, len(mundane) // 2),
			'left': (len(mundane) // 2, 0),
			'right': (len(mundane) // 2, len(mundane) // 2),
		}
		distances = {}
		for start in directions:
			for end in directions:
				if start != end:
					distance = search(mundane, directions[start], directions[end])
					distances[start + end] = distance

		paths[room] = distances

	grid = rooms['T'][0]
	size = 3
	for i in range(size):
		grid = expand(grid, rooms, True)
	grid = expand(grid, rooms, False)

	start_positions = [(x, 0) for x in range(len(grid)) if grid[x][0] == '.']
	end_positions = [(x, len(grid[0]) - 1) for x in range(len(grid[0])) if grid[x][len(grid[0]) - 1] == '.']

	best = None
	for start in start_positions:
		for end in end_positions:
			distance = search(grid, start, end)
			if distance is not None and (best is None or best > distance):
				best = distance

	print(best)


if __name__ == '__main__':
	main()
