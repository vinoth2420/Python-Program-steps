#write a program to print the factorial on a number.

#step1 - taking input from the user as 4
#we perform the step 1, and we see the fact 1 value is 1

#step2 - creating a for loop with range.
#start the loop range in 2, and ending the range is given by the user 4
#here the loop range is 2 to 4, here the range is 2,3,4
#getting the number form the loop, it is inside the range of the loop
#we perform the fact*num

#iteration 1 - getting a number form the range
#fact=1, num=2(fact=1*2)
#fact value is 2

#iteration 2 - getting a number form the range
#getting the number form the loop, it is inside the range of the loop
#we perform the fact*num
#fact=2, num=3(fact=2*3)
#fact value is 6

#iteration 3 - getting a number form the range
#getting the number form the loop, it is inside the range of the loop
#we perform the fact*num
#fact=6 , num=4(fact=6*4)
#fact value is 24

#step4 - ending the for loop with range.

#step5 - print the value of fact of 4 is 24 .

n = int(input())
fact = 1
for num in range(2, n + 1):
    fact *= num
print(fact)
