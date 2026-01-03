#finding number of components in graph

graph = {
    '1': ['2'],
    '2': ['1','3','4'],
    '3': ['2','4'],
    '4': ['2','3'],
    '5': ['6'],
    '6': ['5'],
    '7': ['8'],
    '8': ['7','9'],
}

component=[]
count=0

def dfs(graph, source):
    visited=set()
    stack=[source]
    while stack:
        node=stack.pop()
        if node not in visited:
            visited.add(node)
            component.append(node)
            print(node)
            for neighbour in reversed(graph.get(node,[])):
                stack.append(neighbour)

for item in graph:
    if item not in component:
        count=count+1
        dfs(graph,item)

print('This is the number of components;',count)



