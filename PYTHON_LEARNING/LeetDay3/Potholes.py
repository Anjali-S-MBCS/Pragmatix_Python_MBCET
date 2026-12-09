class Bike:
    n=4
    def findPath(self, maze, row, col, path):
        if row<0 or col<0 or row>=self.n or col>=self.n: #invalid
            return False
        if maze[row][col]==0: #pothole
            return False
        if row==self.n-1 and col==self.n-1: #destination
            print(path)
            return True
        maze[row][col]=0 
        if self.findPath(maze, row+1, col, path+"D"): #down
            return True
        if self.findPath(maze, row, col+1, path+"R"): #right
            return True
        maze[row][col]=1
        return False

# main           
maze=[
    [1,1,0,1],  
    [1,1,0,1], 
    [0,1,1,1], 
    [1,0,1,1]]
path=""
obj=Bike()
obj.findPath(maze, 0, 0, path)
    
        
        
            