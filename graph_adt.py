import heapq


# Edge Type
class Edge:
    def __init__(self, vertex, weight):
        self.vertex = vertex
        self.weight = weight
        self.next = None


# Vertex Type
class Vertex:
    def __init__(self, name):
        self.name = name
        self.first_edge = None
        self.next = None
        self.dist = float("inf")
        self.prev = None
        self.visited = False


# Stack Type
class Stack:
    def __init__(self):
        self.items = []

    # Push
    def push(self, item):
        self.items.append(item)

    # Pop
    def pop(self):
        return self.items.pop()

    # Is Empty
    def is_empty(self):
        return len(self.items) == 0


# Priority Queue Type
class PriorityQueue:
    def __init__(self):
        self.queue = []
        self.index = 0

    # Enqueue
    def enqueue(self, priority, item):
        heapq.heappush(self.queue, (priority, self.index, item))
        self.index += 1

    # Dequeue
    def dequeue(self):
        priority, _, item = heapq.heappop(self.queue)
        return priority, item

    # Is Empty
    def is_empty(self):
        return len(self.queue) == 0


# Graph Type
class Graph:
    def __init__(self):
        self.first = None

    # Find Vertex
    def find_vertex(self, name):
        p = self.first
        while p is not None:
            if p.name.lower() == name.lower():
                return p
            p = p.next
        return None

    # Add Vertex
    def add_vertex(self, name):
        if self.find_vertex(name) is not None:
            return False
        new_vertex = Vertex(name)
        if self.first is None:
            self.first = new_vertex
        else:
            p = self.first
            while p.next is not None:
                p = p.next
            p.next = new_vertex
        return True

    # Delete Vertex
    def delete_vertex(self, name):
        target = self.find_vertex(name)
        if target is None:
            return False

        p = self.first
        while p is not None:
            self._remove_edge_from(p, target)
            p = p.next

        if self.first == target:
            self.first = target.next
        else:
            p = self.first
            while p.next != target:
                p = p.next
            p.next = target.next
        return True

    # Find Edge
    def find_edge(self, v_from, v_to):
        e = v_from.first_edge
        while e is not None:
            if e.vertex == v_to:
                return e
            e = e.next
        return None

    # Insert Edge
    def _insert_edge(self, v_from, v_to, weight):
        new_edge = Edge(v_to, weight)
        new_edge.next = v_from.first_edge
        v_from.first_edge = new_edge

    # Remove Edge
    def _remove_edge_from(self, v_from, v_to):
        e = v_from.first_edge
        prev = None
        while e is not None:
            if e.vertex == v_to:
                if prev is None:
                    v_from.first_edge = e.next
                else:
                    prev.next = e.next
                return True
            prev = e
            e = e.next
        return False

    # Add Edge
    def add_edge(self, name1, name2, weight):
        v1 = self.find_vertex(name1)
        v2 = self.find_vertex(name2)
        if v1 is None or v2 is None:
            return "Vertex not found."
        if v1 == v2:
            return "An edge cannot connect a vertex to itself."
        if weight <= 0:
            return "Weight must be greater than 0."
        if self.find_edge(v1, v2) is not None:
            return "Edge already exists."
        self._insert_edge(v1, v2, weight)
        self._insert_edge(v2, v1, weight)
        return "OK"

    # Delete Edge
    def delete_edge(self, name1, name2):
        v1 = self.find_vertex(name1)
        v2 = self.find_vertex(name2)
        if v1 is None or v2 is None:
            return False
        if not self._remove_edge_from(v1, v2):
            return False
        self._remove_edge_from(v2, v1)
        return True

    # Count Vertex
    def count_vertex(self):
        n = 0
        p = self.first
        while p is not None:
            n += 1
            p = p.next
        return n

    # Show Graph
    def show(self):
        if self.first is None:
            print("Graph is empty.")
            return
        p = self.first
        while p is not None:
            neighbors = []
            e = p.first_edge
            while e is not None:
                neighbors.append(f"{e.vertex.name}({e.weight})")
                e = e.next
            print(f"{p.name} -> " + (", ".join(neighbors) if neighbors else "-"))
            p = p.next

    # Adjacency List
    def adjacency(self):
        result = []
        p = self.first
        while p is not None:
            neighbors = []
            e = p.first_edge
            while e is not None:
                neighbors.append((e.vertex.name, e.weight))
                e = e.next
            result.append((p.name, neighbors))
            p = p.next
        return result

    # Reset Vertex
    def _reset(self):
        p = self.first
        while p is not None:
            p.dist = float("inf")
            p.prev = None
            p.visited = False
            p = p.next

    # Greedy Shortest Path
    def shortest_path(self, start_name, end_name):
        start = self.find_vertex(start_name)
        end = self.find_vertex(end_name)
        if start is None or end is None:
            return None, None

        self._reset()
        start.dist = 0
        pq = PriorityQueue()
        pq.enqueue(0, start)

        while not pq.is_empty():
            dist, u = pq.dequeue()
            if u.visited:
                continue
            u.visited = True
            if u == end:
                break

            e = u.first_edge
            while e is not None:
                v = e.vertex
                new_dist = dist + e.weight
                if not v.visited and new_dist < v.dist:
                    v.dist = new_dist
                    v.prev = u
                    pq.enqueue(new_dist, v)
                e = e.next

        if end.dist == float("inf"):
            return None, None

        stack = Stack()
        p = end
        while p is not None:
            stack.push(p)
            p = p.prev

        route = []
        before = None
        while not stack.is_empty():
            v = stack.pop()
            segment = 0 if before is None else v.dist - before.dist
            route.append((v.name, segment))
            before = v
        return route, end.dist
