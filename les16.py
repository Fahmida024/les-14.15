#cycle graphs
#create the graph using the given numbers of edges

from collections import defaultdict

class Graph():
    def __init__(self,verticles):
        self.graph=defaultdict(list)
        self.V=verticles
    
    def addEdge(self,u,v):
        self.graph[u].append(v)

    def isCycle(self,v,visited,recStack):
        visited[v]=True
        recStack[v]=True
        for neighbour in self.graph[v]:
            if visited[neighbour]==False:
                if self.isCycle(neighbour,visited,recStack)==True:
                    return True
            elif recStack[neighbour]==True:
                    return True
        recStack[v]=False
        return False

    def checkCycle(self):
        visited=[False]*(self.V+1)
        recStack=[False]*(self.V+1)
        for node in range(self.V):
            if visited[node]==False:
                if self.isCycle(node,visited,recStack)==True:
                    return True
        return False
        
g=Graph(4)
g.addEdge(0,1)
g.addEdge(0,2)
g.addEdge(1,2)
g.addEdge(2,0)
g.addEdge(2,3)
g.addEdge(3,3)

if g.checkCycle()==1:
    print('graph has a cycle')
else:
    print('graph has no cycle')




