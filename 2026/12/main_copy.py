from collections import deque
import heapq

NEIGHBORS = {
	'top': (-1, 0, 'bottom'),
	'bottom': (1, 0, 'top'),
	'left': (0, -1, 'right'),
	'right': (0, 1, 'left'),
}


def search(grid, start, end):
	queue = deque([(start, 0)])
	seen = {start}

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


def search_recursive(grid, paths, start, end):
	queue = [(0, start)]
	seen = {start: 0}

	while len(queue) > 0:
		steps, cur = heapq.heappop(queue)
		if steps > seen[cur]:
			continue

		if cur == end:
			return steps

		row, col, direction = cur
		room = grid[row][col]

		for next_dir in NEIGHBORS:
			if next_dir != direction:
				dist = paths[room][direction + next_dir]
				if dist is not None:
					next_state = (row, col, next_dir)
					if next_state not in seen or steps + dist < seen[next_state]:
						seen[next_state] = steps + dist
						heapq.heappush(queue, (steps + dist, next_state))

		dr, dc, opposite = NEIGHBORS[direction]
		new_r = row + dr
		new_c = col + dc

		if new_r >= 0 and new_c >= 0 and new_r < len(grid) and new_c < len(grid[new_r]):
			next_state = (new_r, new_c, opposite)
			if next_state not in seen or steps + 1 < seen[next_state]:
				seen[next_state] = steps + 1
				heapq.heappush(queue, (steps + 1, next_state))

	return None


def main():
	with open('input.txt') as f:
		data = f.read().strip().split('\n\n\n')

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
			'right': (len(mundane) // 2, len(mundane) - 1),
		}
		distances = {}
		for start in directions:
			for end in directions:
				if start != end:
					distance = search(mundane, directions[start], directions[end])
					distances[start + end] = distance

		paths[room] = distances

	size = 8
	for _ in range(size + 1):
		new_paths = {}
		for room in rooms:
			recursive = rooms[room][0]
			directions = {
				'top': (0, len(recursive) // 2, 'top'),
				'bottom': (len(recursive) - 1, len(recursive) // 2, 'bottom'),
				'left': (len(recursive) // 2, 0, 'left'),
				'right': (len(recursive) // 2, len(recursive) - 1, 'right'),
			}
			distances = {}
			for start in directions:
				for end in directions:
					if start != end:
						distance = search_recursive(recursive, paths, directions[start], directions[end])
						distances[start + end] = distance

			new_paths[room] = distances

		paths = new_paths

	print(paths['T']['leftright'])


if __name__ == '__main__':
	main()
