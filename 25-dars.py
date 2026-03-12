#24.01.2025
#mavzu: matritsa
yMax=1
yMax=5
xMax=1
xMax=5
for x in range(1,11):
    print()
    for y in range(1,11):
        if  x+y <= 10:
         print("+*.-/", end="  ")
        else:
            print(end="      ")


# Matritsa

xMax = 10
xMin = 1
yMax = 10
yMin = 1
for x in range(1,11):
    print()
    for y in range(1,11):
        if x == xMin or y == yMin or y == yMax or x == xMax:
            print(1, end="   ")
        elif y - yMin == 1 or x-xMin == 1 or yMax-y == 1 or xMax-x==1:
            print(2, end="   ")
        elif y - yMin == 2 or x-xMin == 2 or yMax-y == 2 or xMax-x==2:
            print(3, end="   ")
        elif y - yMin == 3 or x-xMin == 3 or yMax-y == 3 or xMax-x==3:
            print(4, end="   ")
        elif y - yMin == 4 or x-xMin == 4 or yMax-y == 4 or xMax-x==4:
            print(5, end="   ")
        else :
            print("(*/ω＼*)", end="    (*/ω＼*)")