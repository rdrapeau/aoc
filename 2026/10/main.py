POSSIBLE = [(1, 0), (-1, 0), (0, -1), (0, 1)]


def check_valid_paths(possible_paths, robots, paths_chosen_so_far):
	if len(robots) == 0:
		return paths_chosen_so_far

	robot = robots.pop()
	
	for safe in possible_paths[robot]:
		safe_paths = possible_paths[robot][safe]
		if len(safe_paths) == 0 or safe in paths_chosen_so_far:
			continue

		for safe_path in safe_paths:
			paths_chosen_so_far[safe] = safe_path

			choices = paths_chosen_so_far.values()
			min_length = min([len(choice) for choice in choices])
			bad_path = False
			for i in range(min_length):
				if len(set([p[i] for p in choices])) < len(choices):
					bad_path = True

			if not bad_path:
				result = check_valid_paths(possible_paths, robots, paths_chosen_so_far)
				if result is not None:
					return result

			del paths_chosen_so_far[safe]

	robots.append(robot)
	return None



def in_bounds_and_free(region, row, col):
	return row >= 0 and col >= 0 and row < len(region) and col < len(region[row]) and region[row][col] != '#'


def find_path(region, start, end):
	queue = [(start, [start])]
	possible_paths = []
	seen = set()
	while len(queue) > 0:
		cur, path_so_far = queue.pop(0)

		if cur == end:
			possible_paths.append(path_so_far)
			continue

		for r, c in POSSIBLE:
			next_r = cur[0] + r
			next_c = cur[1] + c
			next_pos = (next_r, next_c)
			if in_bounds_and_free(region, next_r, next_c) and next_pos not in seen:
				seen.add(next_pos)
				queue.append((next_pos, list(path_so_far) + [next_pos]))

	return possible_paths


def min_needed(region):
	robot_positions = []
	safe_positions = []
	for row in range(len(region)):
		for col in range(len(region[row])):
			if region[row][col] == '@':
				robot_positions.append((row, col))
			elif region[row][col] == 'S':
				safe_positions.append((row, col))

	possible_paths = {}
	for robot in robot_positions:
		possible_paths[robot] = {}
		for safe in safe_positions:
			result = find_path(region, robot, safe)
			if result is not None:
				possible_paths[robot][safe] = result

	ans = check_valid_paths(possible_paths, robot_positions, {})
	return sum([len(ans[r]) - 1 for r in ans])

			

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
	res = 1
	for x in min_steps:
		res *= x

	print(res)




if __name__ == '__main__':
	main()