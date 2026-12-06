

def main():
	with open('input.txt') as f:
		data = f.read().strip().split()

	multiply = [6, 9]
	divide = [2]
	append = [5, 7]
	transform = {'0':'9', '1':'9'}

	answers = set()
	# queue = [(0, 0)]
	queue = [0]

	# while len(queue) > 0:
	# 	num, num_turns = queue.pop()
	# 	if num_turns == 3:
	# 		answers.add(num)
	# 	else:
	# 		for x in multiply:
	# 			queue.append((num * x, num_turns + 1))
	# 		for x in divide:
	# 			queue.append((num // x, num_turns + 1))
	# 		for x in append:
	# 			queue.append((num * 10 + x, num_turns + 1))
			
	# 		num_str = str(num)
	# 		for x in transform:
	# 			queue.append((int(num_str.replace(x, transform[x])), num_turns + 1))

	# 		back = str(num)[:-1]
	# 		queue.append((0 if back == '' else int(back), num_turns + 1))

	# 		octal = int(str(oct(num))[2:])
	# 		queue.append((octal, num_turns + 1))

	while len(queue) > 0:
		num = queue.pop()
		for x in multiply:
			next_num = num * x
			if next_num not in answers and next_num <= 9999:
				queue.append(next_num)
				answers.add(next_num)

		for x in divide:
			next_num = num // x
			if next_num not in answers:
				queue.append(next_num)
				answers.add(next_num)

		for x in append:
			next_num = num * 10 + x
			if next_num not in answers and next_num <= 9999:
				queue.append(next_num)
				answers.add(next_num)
		
		num_str = str(num)
		for x in transform:
			next_num = int(num_str.replace(x, transform[x]))
			if next_num not in answers:
				queue.append(next_num)
				answers.add(next_num)

		back = str(num)[:-1]
		back = 0 if back == '' else int(back)
		if back not in answers:
			queue.append(back)
			answers.add(back)

		octal = int(str(oct(num))[2:])
		if octal not in answers and octal <= 9999:
			answers.add(octal)
			queue.append(octal)

	print(sum(answers))

	



if __name__ == '__main__':
	main()