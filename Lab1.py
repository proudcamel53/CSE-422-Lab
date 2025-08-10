#task1
import heapq
input_file=open("input1.txt", "r")
output_file=open("output1.txt", "w")
maze_size=(input_file.readline().split())
row=int(maze_size[0])
col=int(maze_size[1])
n=(input_file.readline().split())
start1=int(n[0])
start2=int(n[1])
start=(start1, start2)
m=(input_file.readline().split())
end1=int(m[0])
end2=int(m[1])
goal=(end1, end2)
maze=[]
for i in range(row):
    maze.append(list(input_file.readline().strip()))
way=""
def heuristic(current, goal):
    return abs(current[0]-goal[0])+abs(current[1]-goal[1])
def search(maze,row,col,start1,start2,end1,end2,goal,way):
    priority_queue=[]
    heapq.heappush(priority_queue,(heuristic((start1,start2),(end1,end2)),0,(start1,start2),way)) #heuristic value, actual cost, current position ,path it will take;
    visited=[]
    moves = {(-1,0):"U",(1,0):"D",(0,-1):"L",(0,1):"R"}
    while priority_queue!=[]:
        h,cost,current,way=heapq.heappop(priority_queue)    
        if (current[0],current[1])==(end1,end2):
            return f"{len(way)}\n{way}"
        if current not in visited:
            visited.append(current)
            for i in moves.keys():
                x1=current[0]+i[0]
                y1=current[1]+i[1]
                if x1>=0 and x1<row and y1>=0 and y1<col:
                    if maze[x1][y1]=='0':
                        child=(x1,y1)   
                        if child in visited:
                            continue
                        else:
                            new_cost=cost+1
                            new_h=new_cost+heuristic(child,goal)
                            heapq.heappush(priority_queue,(new_h,new_cost,child,way+moves[i]))      #will push all possible childs for a single node                
    return -1
path=search(maze,row,col,start1,start2,end1,end2,goal,way)
output_file.write(str(path))

#task2
input_file=open("input2.txt","r")
output_file=open("output2.txt","w")
node,edge=input_file.readline().strip().split()
node=int(node)
edge=int(edge)
start,goal=input_file.readline().strip().split()
start=int(start)    
goal=int(goal)
line=[]
for i in range(node):
    line.append((input_file.readline().split()))
heuristic={int(i[0]):int(i[1]) for i in line}
graph={i:[] for i in range(1,edge)}
for i in range(1,edge):
    nodes=input_file.readline().split()
    a=int(nodes[0])
    b=int(nodes[1])
    graph[a].append(b)
    graph[b].append(a)
queue=[goal]
visited=[goal]
parent_distance={goal:0}
def BFS(graph,queue,visited,parent_distance):  #using bfs from the goal node to fine all the cost of the parent nodes
    if queue==[]:
        return parent_distance
    else:
        current=queue.pop(0)
        for parent in graph[current]:
            if parent in visited:
                continue
            else:
                visited.append(parent)
                parent_distance[parent]=parent_distance[current]+1
                queue.append(parent)
        return BFS(graph,queue,visited,parent_distance)
parent_distance=BFS(graph,queue,visited,parent_distance)
admissible=[]
for i in range (1,node+1):
    if heuristic[i]>parent_distance[i]:
        admissible.append(i)
if len(admissible)==0:
    output_file.write(f'{1}')
else:
    output_file.write (f"{0}\n")
    output_file.write(f"here nodes {admissible} are inadmissible")
    