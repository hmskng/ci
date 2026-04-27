import heapq
from collections import deque

class Graph:
    def __init__(self):
        self.graph = {}

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []
            print(f"Node '{node}' added.")
        else:
            print("Error: Node already exists.")

    def add_edge(self, node1, node2, weight=1):
        if node1 in self.graph and node2 in self.graph:
            self.graph[node1].append([node2, int(weight)])
            self.graph[node2].append([node1, int(weight)])
            print(f"Edge added: {node1} <-> {node2} (Weight: {weight})")
        else:
            print("Failure: One or both nodes not found.")

    def display(self):
        print("\n--- Current Graph (Adjacency List) ---")
        for node, neighbors in self.graph.items():
            print(f"{node}: {neighbors}")
        print("--------------------------------------\n")

    def a_star(self, start, goal, heuristics):
        if start not in self.graph: return False
        fringe = [(heuristics[start], 0, start, [start])]
        visited = {}
        print("Fringe:",start)
        while fringe:
            f, g, current, path = heapq.heappop(fringe)

            if current in visited and visited[current] <= g:
                continue
            visited[current] = g
            print("current visited:",current)
            if current == goal:
                print()
                print(f"A* Path: {' -> '.join(path)} (Total Cost: {g})")
                return True
            print("Fringe after node visit:",end="")
            for x,y,z,add in fringe:
                print(f" {(y,z)}",end="")
            print()
            print("\nChild of Current Node and f(n):",end="")
            for neighbor, weight in self.graph[current]:
                new_g = g + weight
                new_f = new_g + heuristics.get(neighbor, 0)
                heapq.heappush(fringe, (new_f, new_g, neighbor, path + [neighbor]))
                print(f"{neighbor,weight+heuristics.get(neighbor,0)}",end="")
            print()
            print()
        print("Goal not reachable.")
    def remove_edge(self, node1, node2):
        if node1 in self.graph and node2 in self.graph:
            # Filter out the neighbor from both adjacency lists
            self.graph[node1] = [edge for edge in self.graph[node1] if edge[0] != node2]
            self.graph[node2] = [edge for edge in self.graph[node2] if edge[0] != node1]
            print(f"Edge removed: {node1} <-> {node2}")
        else:
            print("Failure: One or both nodes not found.")

    def remove_node(self, node):
        if node in self.graph:
            for other_node in self.graph:
                self.graph[other_node] = [edge for edge in self.graph[other_node] if edge[0] != node]
            del self.graph[node]
            print(f"Node '{node}' and all its connections removed.")
        else:
            print("Error: Node does not exist.")


obj = Graph()
print("Commands: 1:Add Node, 2:Add Edge,  3:A*, 4:Display, 5:Remove Node, 6:Remove Edge, 0:Exit")
while True:
    try:
        op = int(input("\nEnter choice: "))
        if op == 1:
            obj.add_node(input("Enter node name: "))
        elif op == 2:
            n1, n2, w = input("Enter node1, node2, and weight: ").split()
            obj.add_edge(n1, n2, w)
        elif op == 3:
            s, g = input("Enter start and goal: ").split()
            h_map = {}
            for node in obj.graph:
                h_map[node] = int(input(f"Heuristic for {node}: "))
            obj.a_star(s, g, h_map)
        elif op == 4:
            obj.display()
        elif op == 5:
            obj.remove_node(input("Enter node to remove: "))
        elif op == 6:
            n1, n2 = input("Enter node1 and node2 to remove edge: ").split()
            obj.remove_edge(n1, n2)
        elif op == 0:
            break
    except Exception as e:
        print(f"Error: {e}. hPlease check your input format.")
