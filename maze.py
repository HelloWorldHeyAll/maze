from collections import deque

maze = [
    ['.',  '#',  '#',  '.',  '.',  '.',  '.',  '#',  '.',  '.',  '.',  '.'],
    ['.',  '.',  '.',  '.',  '#',  '#',  '.',  '.',  '.',  '.',  '#',  '.'],
    ['.',  '#',  '#',  '.',  '.',  '.',  '.',  '#',  '.',  '#',  '.',  '.'],
    ['.',  '.',  '.',  '#',  '.',  '#',  '.',  '.',  '.',  '.',  '.',  '#'],
    ['.',  '#',  '.',  '.',  '.',  '.',  '.',  '#',  '.',  '#',  '.',  '.']
]

start=(0,0)
target=(4,11)

q=deque()
q.append((start,0))

visited={start}

while q:
    (x,y),uzaklık=q.popleft()

    if (x,y)==target:
        print(f'En kısa mesafe: {uzaklık}')
        break

    for nx,ny in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
        if (nx,ny) not in visited and 0<=nx<5 and 0<=ny<12 and maze[nx][ny]=='.':
            visited.add((nx,ny))
            q.append(((nx,ny), uzaklık + 1))