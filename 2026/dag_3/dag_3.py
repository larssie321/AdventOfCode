import sys

file =  open("input.txt", "r")
content = file.read()    
  
veld = [list(row) for row in content.splitlines()]
len_veld = len(veld)
hoog_veld = len(veld[0])

p = []
for r in range(len_veld):
    for c in range(hoog_veld):
        if veld[r][c]=='#':
            p.append((r,c))
PS = set(p)

ans = 0
for p1 in p:
    for p2 in p:
        r0, c0 = p1
        r1, c1 = p2
        if r0<r1 and c0<c1 and (r0,c1) in PS and (r1,c0) in PS and r1-r0 == c1-c0:
            ans += 1
print(ans)
