from functools import cache

@cache
def dfs(expressions, i, min_bound, max_bound):
	if min_bound > max_bound:
		return 0
	elif i == len(expressions):
		if min_bound > 2026 or max_bound < 2026:
			return 0

		return 1

	expression, check = expressions[i]
	if check is None:
		acc = min_bound
		new_min = eval(expression)
		
		acc = max_bound
		new_max = eval(expression)

		result = dfs(expressions, i + 1, min(new_min, new_max), max(new_min, new_max))
	else:
		result = 0
		val = int(check.split(' ')[-1])

		if '<' in check:
			meet_min, meet_max = min_bound, min(max_bound, val - 1)
			skip_min, skip_max = max(min_bound, val), max_bound
		else:
			meet_min, meet_max = max(min_bound, val + 1), max_bound
			skip_min, skip_max = min_bound, min(max_bound, val)

		# Meet the check and take the eval
		if meet_min <= meet_max:
			acc = meet_min
			new_min = eval(expression)

			acc = meet_max
			new_max = eval(expression)

			result += dfs(expressions, i + 1, min(new_min, new_max), max(new_min, new_max))

		# Skip
		if skip_min <= skip_max:
			result += dfs(expressions, i + 1, skip_min, skip_max)

	return result


def main():
	with open('input.txt') as f:
		data = f.readlines()

	# acc = 2026
	expressions = []
	for line in data:
		line = line.strip()
		# should_apply = True
		check = None
		if 'if' in line:
			check = line.split(' if ')[1]
			# should_apply = eval(check)

		# if should_apply:
			# acc = eval(line.split(' if ')[0].split(' = ')[1])
		expressions.append((line.split(' if ')[0].split(' = ')[1], check))

	print(dfs(tuple(expressions), 0, -10**30, 10**30))


if __name__ == '__main__':
	main()
