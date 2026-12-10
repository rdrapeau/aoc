# Disclaimer: AI was used to solve Part 2

from math import isqrt

def main():
	with open('input.txt') as f:
		data = f.readlines()

	start = 1344 + 100000000000000
	length = 16
	password = 'pwbtjcvn'

	# start = 60 + 100000000000000
	# length = 8
	# password = 'abcde'

	result = []
	# Trace each 1-based password index `p` backward until it lands inside the initial seed.
	# Because each hop jumps from ~n^2/2 back to < 2n (roughly sqrt(p)), 10^14 takes only ~6 hops.
	for p in range(start, start + length):
		while p > len(password):
			# Step A: Find which step `n` created position `p`.
			# Step 1 adds 1 char, step 2 adds 2 chars, ..., step n adds n chars,
			# so total length after step n is: s_n = len(password) + n * (n + 1) // 2.
			# We want the smallest integer n where n * (n + 1) // 2 >= d (with d = p - len(password)).
			# Solving n^2 + n - 2d = 0 via the quadratic formula and rounding up with exact integer sqrt:
			d = p - len(password)
			n = (isqrt(8 * (d - 1) + 1) + 1) // 2
			s_n = len(password) + n * (n + 1) // 2

			# Step B: Find which earlier 1-based index `p` was copied from during step `n`.
			# Step `n` took positions [n .. 2n - 1] and appended them in reverse into [.. s_n].
			# Because of the reversal, the very end (s_n) came from position `n`, and moving
			# (s_n - p) slots left from the end moves (s_n - p) slots right from `n`:
			p = n + (s_n - p)

		# `p` is now 1..len(password), so convert from 1-based index to 0-based Python index.
		result.append(password[p - 1])

	print(''.join(result))

if __name__ == '__main__':
	main()