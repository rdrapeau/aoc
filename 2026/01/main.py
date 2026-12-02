
def main():
	with open('input.txt') as f:
		data = f.read()
		lines = [int(x) for x in data.split('\n')]
	
	count = {}
	for line in lines:
		count[line] = count.get(line, 0) + 1

	pairs = []
	for c in count:
		pairs.append((count[c], c))
	
	pairs.sort()

	print(pairs[0][1] * pairs[1][1] * pairs[2][1])


if __name__ == '__main__':
	main()