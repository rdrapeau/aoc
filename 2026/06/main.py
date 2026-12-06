
def dist(grid, a, b):
	queue = [(a, 0)]
	seen = set([a])
	while len(queue) > 0:
		node, d = queue.pop(0)
		if node == b:
			return d

		for neighbor in grid[node]:
			if neighbor not in seen:
				queue.append((neighbor, d + 1))
				seen.add(neighbor)


def manhattan_trilateration(points, distances):
	rotated_anchors = []
	candidate_u = set()
	candidate_v = set()

	for (x, y), d in zip(points, distances):
		u_i = x + y
		v_i = x - y
		rotated_anchors.append((u_i, v_i, d))

		candidate_u.update([u_i + d, u_i - d])
		candidate_v.update([v_i + d, v_i - d])

	valid_points = []
	for u in candidate_u:
		for v in candidate_v:
			if (u + v) % 2 != 0:
				continue

			if all(max(abs(u - u_i), abs(v - v_i)) == d for u_i, v_i, d in rotated_anchors):
				x = (u + v) // 2
				y = (u - v) // 2
				valid_points.append((x, y))

	return valid_points



def main():
	with open('input.txt') as f:
		data = f.readlines()
		grid = {}
		for line in data:
			a, bs = line.strip().split('-')
			
			if a not in grid:
				grid[a] = set()

			for b in bs.split(','):
				grid[a].add(b)
				if b not in grid:
					grid[b] = set()

				grid[b].add(a)

	# corners = [x for x in grid if len(grid[x]) == 2]
	# candidates = [x for x in grid if len(grid[x]) == 4]
	# for c in candidates:
	# 	distances = [dist(grid, c, corner) for corner in corners]
	# 	if distances[0] == distances[1] == distances[2] == distancbes[3]:
	# 		print(c)

	anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
	distances = [dist(grid, '2026', x) for x in anchors]
	ans = manhattan_trilateration(anchors.values(), distances)

	if len(ans) != 1:
		for node in grid:
			if node in anchors or node == '2026':
				continue

			n_distances = [dist(grid, node, a) for a in anchors]
			new_point = manhattan_trilateration(anchors.values(), n_distances)
			if len(new_point) == 1:
				ans = manhattan_trilateration(list(anchors.values()) + new_point, distances + [dist(grid, '2026', node)])
				if len(ans) == 1:
					break

	print(ans[0])



if __name__ == '__main__':
	main()