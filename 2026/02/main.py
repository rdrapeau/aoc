
def main():
	with open('input.txt') as f:
		data = f.read().strip()
	
	path = 'roygbv'


	# running_count = 0
	# index = 0
	# for c in data:
	# 	found = path.index(c)

	# 	if found == index:
	# 		running_count += len(path)
	# 	else:
	# 		if found >= index:
	# 			running_count += found - index
	# 		else:
	# 			running_count += (len(path) - index) + found

	# 		index = found

	pool = {c: 0 for c in path}
	for c in data:
		pool[c] = pool.get(c, 0) + 1


	index = 0
	running_count = 0
	for _ in range(len(data)):
		cur = path[index]

		for i in range(len(path)):
			next_i = i * -1
			next_c = path[next_i]

			if pool[next_c] > 0:
				pool[next_c] -= 1
				next_index = path.index(next_c)

				if next_index == index:
					running_count += len(path)
				else:
					if next_index >= index:
						running_count += next_index - index
					else:
						running_count += (len(path) - index) + next_index

				print('cur: ' + cur + ', next: ' + next_c + ', dist: ' + str(running_count))
				index = next_index
				break


	print(running_count)

	



if __name__ == '__main__':
	main()