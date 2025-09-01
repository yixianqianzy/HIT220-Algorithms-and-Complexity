class Graph(): 
  
    def __init__(self, vert):
    #intialise with vert size for vertices
        self.Vertices = vert
        self.graph = [[0 for column in range(vert)] for row in range(vert)]
        #create graph - empty
        
    # A function to check if the current color assignment is valid for vertex v
    def isValid(self, v, colour, c):
        for i in range(self.Vertices):
        #iterate over edge vertices and check if same colour used
            if self.graph[v][i] == 1 and colour[i] == c: 
                return False
        return True
      
    # A recursive utility function to solve k coloring  problem
    # Iterate over 1 to range (vert)
    def graphColourCheck(self, k, colour, v):
        
        if v == self.Vertices:
        #covered all vertices - checked last vertex through previous edges
            return True
  
        for i in range(1, k + 1):
            if self.isValid(v, colour, i) == True:
                colour[v] = i
                #recursion for next vertex
                if self.graphColourCheck(k, colour, v + 1) == True:
                    return True
                colour[v] = 0
        return False
    def graphColouring(self, k):
    #set up colour map for vertices
        colour = [0] * self.Vertices
        if not self.graphColourCheck(k, colour, 0):
            return False
        print("Correct Colouring")
        # Print the solution 
        print ("A ",k," colouring solution exist and the assigned colours per vertices is:") 
        for i in range(self.Vertices): 
            print ("Vertex:",i," Colour:",colour[i]),
        print (' ')
       
        
if __name__ == "__main__":
        # Example use
# Driver Code 
    g = Graph(6)
   
    # Create following graph and
    # test whether it is k colorable
    #(3)---(2)---(5)
    #     / | \   |
    #    /  |  \  |
    #   /   |   \ |
    #(0)---(1)  (4)
    g.graph = [[0, 1, 1, 0, 0, 0], [1, 0, 1, 0, 0, 0], [1, 1, 0, 1, 1, 1], [0, 0, 1, 0, 0, 0],[0, 0, 1, 0, 0, 1], [0, 1, 1, 0, 1, 0]]
    k = 3
    g.graphColouring(k)
  
