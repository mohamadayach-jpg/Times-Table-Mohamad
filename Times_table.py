# ask the user for a positive integer
num = int(input("Enter a positive integer: "))

#initialize counter 
count = 0

#multiply through the numbers from 10 to 20 with the user's number
while ( count <= 20):
    print(str(count) + "*" + str(num) + "=" + str(count * num))
    count = count + 1
    