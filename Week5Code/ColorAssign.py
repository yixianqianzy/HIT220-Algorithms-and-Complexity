#This just searches through the entire graph to enumerate nodes - work with the code, making changes
from graphics import *

#install python-tk on your system
#pip install Tk
spacing =100
class Graph:

    # Constructor
    def __init__(self, edges, N):
        #create array of arrays for each vertex
        self.adj = [[] for _ in range(N)]

        # add edges to the undirected graph - an array of buckets for each node
        for (src, dest) in edges:
            self.adj[src].append(dest)
            self.adj[dest].append(src)
            
        print (self.adj)
      
    def colorGraph( graph, N):

        # assign color to vertex one by one
        for u in range(N):
            
                # set to store color of adjacent vertices of u
                # check colors of adjacent vertices of u and store in set
                assigned = set([result.get(i) for i in graph.adj[u] if i in result])
                
                # check for first free color
                color = 1
                for c in assigned:
                    if color != c:
                        break
                    color = color + 1
                
                # assigns vertex u the first available color
                result[u] = color
                
        for v in range(N):
            print("Color assigned to vertex", v, "is", colors[result[v]])
        
        
        
            (x,y) =position[v]
            pt=Point(x,y)
            cir = Circle(pt, 25)
            cir.draw(win)
            cir.setOutline('red')
            cir.setFill(colors[result[v]])
            Text(Point(x ,y), v).draw(win)
            
            for edge in graph.adj[v]:
                pt=Point(x,y)
                (x1,y1) =position [edge]
                
                cir = Circle(pt, 25)
                cir.draw(win)
                cir.setOutline('red')
                
                line = Line(pt, Point(x1,y1))
                line.draw(win)
            
        print (result)
            #note set order is not in order of adding
       
        input('Press return')
        win.close()
# Driver Code
if __name__ == '__main__':

    # Add more colors for graphs with many more vertices
    colors = ["white", "blue", "green", "red", "yellow", "orange", "pink",
              "black", "brown", "white", "purple", "violet"]
 
    # Set number of vertices in the graph
    N = 6
    result={}
   
  
    # note using a list that is emulating a queue in python
    
    #  of graph edges as per above diagram
#    edges = {
#      'A' : ['B','E', 'F'],
#      'B' : ['D', 'E'],
#      'C' : ['D', 'E'],
#      'E' : ['F']
#    }
#repalce with array of tuples as easier to handle as this stage
#these are tuples
    edges=[(0, 1), (0, 4), (0, 5), (1, 3), (1, 4), (2, 3), (2, 4), (4, 5)]
    position =[(100,100), (100,200), (100,300),(200,100),(200,200),(200,300)]
    N = 6
    win = GraphWin("Colouring", 1000,1000)
    # create a graph from edges
    graph = Graph(edges, N)
    
    # color graph using greedy algorithm
    Graph.colorGraph(graph, N)
 
   
