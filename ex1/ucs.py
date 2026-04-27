from collections import deque
class Graph:
    def __init__(self):
        self.graph={}
    def add_node(self,node,cost):
        if node not in self.graph:
            self.graph[node]=[]
            print("Node added")
        else:
            print("Error")
        self.display()
    def delete_node(self,node):
        if node in self.graph:
            del self.graph[node]
            for adj_node in self.graph:
                if node in self.graph[adj_node]:
                    self.graph[adj_node].remove(node)
            print("node removed")
        else:
            print("NOde not found")
        self.display()
    def add_edge(self,node1,node2):
        if node1 in self.graph and node2 in self.graph:
            if node2 not in self.graph[node1]:
                self.graph[node1].append(node2)
            if node1 not in self.graph[node2]:
                self.graph[node2].append(node1)
            print("Added")
        else:
            print("failure")
        self.display()
    def delete_edge(self,node1,node2):
        if node1 in self.graph and node2 in self.graph:
            if node2 in self.graph[node1]:
                self.graph[node1].remove(node1)
            if node1 in self.graph[node2]:
                self.graph[node2].remove(node1)
            print("deleted successfully")
        self.display()
    def display(self):
        print("graph edges:")
        for node,neighbours in self.graph.items():
            print(f'{node}:{neighbours}')
    def uniform_cost_search(start, goal):
        priority_queue=[(0,start)]
        visited = set()
        while priority_queue:
            cost,node = heapq.heappop(priority_queue)
            if node in visited:
                cost, node=heapq.heappop(priority_queue)
            visited.add(node)
            if node==goal:
                print("visited ordered:",visited)
                return True
            for neighbor, weight in self.graph[node]:
                if neighbor not in visited:
                    heapq.heappush(priority_queue,(weight,neighbor))
        print("The node is not rechable")
