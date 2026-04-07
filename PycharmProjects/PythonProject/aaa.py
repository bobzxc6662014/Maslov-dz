from operator import truediv

mass = [1 , 3, 0, 3, 7]
check = True
for i in range(len(mass)):
    for j in range(len(mass)-1 , -1, -1):
        if i<j and i+j == len(mass) - 1:
            if mass[i] != mass[j]:
                check = False
if check == True:
    print("палиндром")
if check == False:
    print("не палиндром")