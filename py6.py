#write a program to check the given number is perfect number or not.

#step1 - taking some value as 6

#step2 - checking the given value is in 0,/2 consider the given value is not perfect number

#step3 - create a loop which run from 1 to half of the given value or type.
#start the loop range in (1,n//2)

#iteration 1 - getting a number form the range of loop.
#getting the number from the loop, check the if condition
#we perform the if condition sod=0
#and enum=1 (6%1==0) it is true
#SOD value get increase SOD+=enum (SOD+0+1)==(sod=1)

#iteration 2 - getting a number form the range of loop.
#getting the number from the loop, check the if condition
#we perform the if condition sod=1
#and enum=2 (6%2==0) it is true
#SOD value get increase SOD+=enum (SOD+1+2)==(sod=3)

#iteration 3 - getting a number form the range of loop.
#getting the number from the loop, check the if condition
#we perform the if condition sod=3
#and enum=3 (6%3==0) it is true
#SOD value get increase SOD+=enum (SOD+3+3)==(sod=6)

#step4 - checking if condition getting number is perfect or not
#check the if the n is false then print the statement n is not perfect number.

#step5 - if the condition is true then print the statement n is perfect number.

n=int(input())
sod= 0
for enum in range(1, (n // 2)+1):
    if n % enum == 0:
        sod+= enum
if sod == n:
    print('n is perfect')
else:
    print('n is not perfect')
