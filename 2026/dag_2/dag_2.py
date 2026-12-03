file =  open("input.txt", "r")
content = str(file.read()).strip()

# R > O > Y > G > B > V
waypoint = ('roygbv') * 600000
stappen = 0
for kont in content:
   print(stappen, len(waypoint))
   while waypoint[stappen] != kont:
      stappen += 1
   stappen += 1
stappen -= 1
print(stappen)
