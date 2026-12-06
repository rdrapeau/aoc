# Cheated with AI

def min_instructions(line):
	"""Return the shortest repeating instruction length that matches all known colors."""
	n = len(line)
	for period in range(1, n + 1):
		if all(
			len({line[i] for i in range(offset, n, period) if line[i] != '?'}) <= 1
			for offset in range(period)
		):
			return period
	return n


def main():
	with open('input.txt') as f:
		data = [row.strip() for row in f if row.strip()]
		data = ''.join(data)

	# print(sum(min_instructions(line) for line in data))
	print(min_instructions(data))

if __name__ == '__main__':
	main()