import heapq

class SearchRoute:
    def __init__(self, places):
        self.graph = {p["name"]: p["distance"] for p in places}

    def ucs(self, start, goal):
        queue = [(0, start, [start])]
        visited = set()

        while queue:
            cost, node, path = heapq.heappop(queue)

            if node == goal:
                return path, cost

            if node in visited:
                continue

            visited.add(node)

            for neighbor, dist in self.graph.get(node, {}).items():
                heapq.heappush(queue, (cost + dist, neighbor, path + [neighbor]))

        return None, float("inf")
