#Task 1

import heapq
f= open('input1.txt','r')
f1= open('output1.txt','w')

height, width = map(int, f.readline().split())
start_row, start_col = map(int, f.readline().split())
exit_row, exit_col = map(int, f.readline().split())
maze = [list(f.readline().strip()) for i in range(height)]

start = (start_row, start_col)
goal = (exit_row, exit_col)

def man_dis(x,y):
    return abs(x[0] - y[0]) + abs(x[1] - y[1])
    
def astar(start,goal,maze,height,width):
    visited = []
    pq = []
    heu = man_dis(start, goal)  
    e_cost = 0                      
    f = e_cost + heu                   
    pos = start
    path = []
    heapq.heappush(pq, (f, e_cost, pos, path))
    dir = ['U', 'D', 'L', 'R']
    dx    = [-1,1,0,0]
    dy    = [0,0,-1,1]

    while pq:
        curr_f, curr_g, curr_pos, curr_path = heapq.heappop(pq)
        if curr_pos == goal:
            return curr_g, curr_path
        if curr_pos not in visited:
            visited.append(curr_pos)
            for i in range(len(dir)):
                new_row = curr_pos[0] + dx[i]
                new_col = curr_pos[1] + dy[i]
                if new_row >= 0 and new_row < height and new_col >= 0 and new_col < width:
                    if maze[new_row][new_col] == '0':
                        new_pos = (new_row, new_col)
                        if new_pos not in visited:
                            new_g = curr_g + 1
                            new_heu = man_dis(new_pos, goal)
                            new_f = new_g + new_heu
                            new_path = curr_path + [dir[i]]
                            heapq.heappush(pq, (new_f, new_g, new_pos, new_path))
        
        
    return -1, []

cost, path = astar(start,goal,maze,height,width)
#print(cost, path)
if cost == -1:
    f1.write("-1\n")
else:
    f1.write(f"{cost}\n")
    f1.write(''.join(path) + '\n')

f.close()
f1.close()

#---------------------------------------------------------------

#Task 2

f = open('input2.txt', 'r')
f1 = open('output2.txt', 'w')

nodes, edges = [int(i) for i in f.readline().split()]
start, goal = [int(i) for i in f.readline().split()]

h_values = [0] * nodes
for i in range(nodes):
    node, h = [int(i) for i in f.readline().split()]
    h_values[node - 1] = h  

graph = []
for i in range(nodes):
    graph.append([])

for i in range(edges):
    u, v = [int(i) for i in f.readline().split()]
    graph[u - 1].append(v - 1) 
    graph[v - 1].append(u - 1)

visited = [0] * nodes
distance = [float('inf')] * nodes
que = []
g = goal - 1
visited[g] = 1
distance[g] = 0
que.append(g)

while que:
    u = que.pop(0)
    for v in graph[u]:
        if visited[v] == 0:
            visited[v] = 1
            distance[v] = distance[u] + 1
            que.append(v)

not_admissible = []
for i in range(nodes):
    if h_values[i] > distance[i]: 
        not_admissible.append(i + 1)  

if not not_admissible:
    f1.write("1\n")  
else:
    f1.write("0\n")  
    f1.write(" ".join(map(str, not_admissible)) + "\n")

f.close()
f1.close()
