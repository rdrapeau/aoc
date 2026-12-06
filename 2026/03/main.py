


def in_bounds_and_corner(grid, row, col):
	return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[row]) and grid[row][col] == '#'


def find_squares(grid):                                                                                                                                                                                                                       
    pts = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '#'}                                                                                                                                                     
    squares = set()                                                                                                                                                                                                                           
    for r1, c1 in pts:                                                                                                                                                                                                                        
        for r2, c2 in pts:                                                                                                                                                                                                                    
            if (r1, c1) == (r2, c2):                                                                                                                                                                                                          
                continue                                                                                                                                                                                                                      
            dr, dc = r2 - r1, c2 - c1                                                                                                                                                                                                         
            c = (r2 - dc, c2 + dr)                                                                                                                                                                                                            
            d = (r1 - dc, c1 + dr)                                                                                                                                                                                                            
            if c in pts and d in pts:                                                                                                                                                                                                         
                squares.add(frozenset([(r1, c1), (r2, c2), c, d]))                                                                                                                                                                            
    return squares 


def main():
	with open('input.txt') as f:
		data = f.readlines()
		grid = [row.strip() for row in data]

	# count = 0
	# for row in range(len(grid)):
	# 	for col in range(len(grid[row])):
	# 		cell = grid[row][col]
	# 		if cell == '#':
	# 			# top left corner
	# 			for i in range(1, len(grid)):
	# 				if in_bounds_and_corner(grid, row + i, col) and in_bounds_and_corner(grid, row, col + i) and in_bounds_and_corner(grid, row + i, col + i):
	# 					count += 1

	print(len(find_squares(grid)))

	



	



if __name__ == '__main__':
	main()