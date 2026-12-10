class Node:

	def __init__(self, id):
		self.id = id
		self.location = None
		self.half_neighbors = set()
		self.distance_neighbors = {}
		self.parent_count = 0
	
	def __str__(self):
		return f"{self.id} {self.location} {self.half_neighbors} {self.distance_neighbors}"


def main():
	with open('input.txt') as f:
		data = f.readlines()
		graph = {}
		for line in data:
			parsed = line.strip().split()

			n1 = parsed[0]
			if n1 not in graph:
				graph[n1] = Node(n1)

			if 'at' in parsed:
				coords = parsed[-1].split(',')
				graph[n1].location = (int(coords[0]), int(coords[1]))
			elif 'from' in parsed:
				n2 = parsed[-1]
				if n2 not in graph:
					graph[n2] = Node(n2)

				distance = parsed[2].split(',')
				distance = int(distance[0]), int(distance[1])
				graph[n1].distance_neighbors[n2] = distance
			elif 'between' in parsed:
				n3, n4 = parsed[-1], parsed[-3]
				if n3 not in graph:
					graph[n3] = Node(n3)

				if n4 not in graph:
					graph[n4] = Node(n4)

				graph[n1].half_neighbors.add((n3, n4))
			else:
				raise Exception('parse error')

	parent_count = {}
	for n in graph:
		node = graph[n]
		count = len(node.half_neighbors) * 2 + len(node.distance_neighbors)
		if node.location is None and count == 0:
			continue
		
		parent_count[n] = count

	topo_order = []
	to_iter = [x for x in parent_count if parent_count[x] == 0]
	while len(to_iter) != 0:
		for to_del in to_iter:
			del parent_count[to_del]
			topo_order.append(to_del)
			for n in graph:
				node = graph[n]
				if to_del in node.distance_neighbors:
					parent_count[n] -= 1

				for y in node.half_neighbors:
					if to_del in y:
						parent_count[n] -= 1

		to_iter = [x for x in parent_count if parent_count[x] == 0]

	for n in topo_order:
		node = graph[n]

		if len(node.half_neighbors) > 0:
			for a, b in node.half_neighbors:
				if graph[a].location is not None and graph[b].location is not None:
					node.location = ((graph[a].location[0] + graph[b].location[0]) / 2, (graph[a].location[1] + graph[b].location[1]) / 2)
		elif len(node.distance_neighbors) > 0:
			for a in node.distance_neighbors:
				if graph[a].location is not None:
					distance = node.distance_neighbors[a]
					node.location = (graph[a].location[0] + distance[0], graph[a].location[1] + distance[1])

	print(graph['SHOVEL'])

	from z3 import Real, Solver
	s = Solver()
	x = {n: Real(f"{n}_x") for n in graph}
	y = {n: Real(f"{n}_y") for n in graph}
	for n, node in graph.items():
		if node.location is not None:
			s.add(x[n] == node.location[0], y[n] == node.location[1])

		for a, b in node.half_neighbors:
			s.add(x[n] == (x[a] + x[b]) / 2, y[n] == (y[a] + y[b]) / 2)

		for a, dist in node.distance_neighbors.items():
			s.add(x[n] == x[a] + dist[0], y[n] == y[a] + dist[1])

	s.check()
	m = s.model()
	print(f"X: {m[x['X']]},{m[y['X']]}")


if __name__ == '__main__':
	main()