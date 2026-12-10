POSSIBLE = [(1, 0), (-1, 0), (0, -1), (0, 1)]

from collections import deque
import heapq

def in_bounds_and_free(region, row, col):
	return row >= 0 and col >= 0 and row < len(region) and col < len(region[row]) and region[row][col] != '#'


def compute_distances(region, safe_positions):
	distances = {}
	queue = deque()
	for safe in safe_positions:
		distances[safe] = 0
		queue.append(safe)

	while len(queue) > 0:
		cur = queue.popleft()
		for r, c in POSSIBLE:
			next_r = cur[0] + r
			next_c = cur[1] + c
			next_pos = (next_r, next_c)
			if in_bounds_and_free(region, next_r, next_c) and next_pos not in distances:
				distances[next_pos] = distances[cur] + 1
				queue.append(next_pos)

	return distances


def heuristic(robot_positions, safe_distances):
	return max([safe_distances[rp] for rp in robot_positions])


def min_needed(region):
	robot_positions = []
	safe_positions = []
	for row in range(len(region)):
		for col in range(len(region[row])):
			if region[row][col] == '@':
				robot_positions.append((row, col))
			elif region[row][col] == 'S':
				safe_positions.append((row, col))

	safe_positions_set = set(safe_positions)
	safe_distances = compute_distances(region, safe_positions)
	queue = [(heuristic(robot_positions, safe_distances), 0, robot_positions)]
	seen = {tuple(robot_positions): 0}
	while len(queue) > 0:
		_, count, robot_positions = heapq.heappop(queue)
		if count > seen[tuple(robot_positions)]:
			continue
		if all(rp in safe_positions_set for rp in robot_positions):
			print(count)
			return count

		for r, c in POSSIBLE:
			next_positions = [(rp[0] + r, rp[1] + c) if in_bounds_and_free(region, rp[0] + r, rp[1] + c) else rp for rp in robot_positions]
			next_key = tuple(next_positions)
			if next_key not in seen or count + 1 < seen[next_key]:
				seen[next_key] = count + 1
				heapq.heappush(queue, (count + 1 + heuristic(next_positions, safe_distances), count + 1, next_positions))
			

def main():
	with open('input.txt') as f:
		data = f.read().split('\n\n')

	regions = []
	for r in data:
		region = []
		for row in r.strip().split('\n'):
			region.append(row)

		regions.append(region)

	min_steps = [min_needed(region) for region in regions]
	print(min_steps)
	res = 1
	for x in min_steps:
		res *= x

	print(res)




if __name__ == '__main__':
	main()