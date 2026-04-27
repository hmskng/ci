from collections import deque
class Graph:
    def __init__(self):
        self.graph={}
    def add_node(self,node):
        if node not in self.graph:
            self.graph[node]=[]
            print("Node added")
        else:
            print("Error")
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
    def delete_edge(self,node1,node2):
        if node1 in self.graph and node2 in self.graph:
            if node2 in self.graph[node1]:
                self.graph[node1].remove(node2)
            if node1 in self.graph[node2]:
                self.graph[node2].remove(node1)
            print("deleted successfully")
        self.display()
    def display(self):
        print("graph edges:")
        for node,neighbours in self.graph.items():
            print(f'{node}:{neighbours}')
    def bfs(self,start,goal):
        if start not in self.graph:
            print("start node is not present")
            return False
        visited=[start]
        fringe=deque(start)
        parent={start:None}
        print("path for start to goal")
        i = 1
        while fringe:
           print("step :",i)
           print("Fringe is :",fringe)
           current=fringe.popleft()
           print("Current Node visited:",current)
           print("Visited Nodes:",visited)
           if current==goal:
                print("\n")
                self.print(parent,start,goal)
                return True
           for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.append(neighbor)
                    parent[neighbor]=current
                    fringe.append(neighbor)
           i=i+1
           print("\n")
        print("goal node not rechable")
        return False

    def dfs(self,start,goal):
        if start not in self.graph:
            print("start node is not present")
            return False
        visited=[start]
        fringe=deque(start)
        parent={start:None}
        print("path for start to goal")
        i = 1
        while fringe:
           print("step :",i)
           print("Fringe is :",fringe)
           current=fringe.pop()
           print("Current Node visited:",current)
           print("Visited Nodes:",visited)
           if current==goal:
                print("\n")
                self.print(parent,start,goal)
                return True
           for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.append(neighbor)
                    parent[neighbor]=current
                    fringe.append(neighbor)
           i=i+1
           print("\n")
        print("goal node not rechable")
        return False
    def print(self,parent,start,goal):
        path=[]
        current=goal
        while current is not None:
            path.append(current)
            current = parent[current]
        path.reverse()
        print(f'The path to reach the node is:{"->".join(path)}')
obj=Graph()
print("Graph options\n1.Add node\n2.Add edge\n3.Delete a node\n4.delete an edge\n5.display graph\n6.find BFS\n7.find DFS\n0.Exit")
while True:
    op=int(input("Enter your choice:"))
    if op==1:
        node=input("Enter node:")
        obj.add_node(node)
    elif op==2:
        node1,node2=input("Enter node 1 and node 2 :").split()
        obj.add_edge(node1,node2)
    elif op==3:
        del_node=input("Enter a node to delete:")
        obj.delete_node(del_node)
    elif op==4:
        node1,node2=input("Enter two node to delete the edge:").split()
        obj.delete_edge(node1,node2)
    elif op==5:
        obj.display()
    elif op==6:
        start,goal=input("Enter the start and goal node:").split()
        obj.bfs(start,goal)
    elif op==7:
        start,goal=input("Enter the start and goal node:").split()
        obj.dfs(start,goal)
    else:
        break
