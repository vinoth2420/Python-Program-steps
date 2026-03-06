#write a program to print how many vowels are present in given string?

#step1 - taking input from the user such as 'hai'

#step2 - create a for loop , consider there is no space not present in the string.

#step3 - create a variable v='aeiouAEIOU' , the v variable contain the vowels characters.

#step4 - create a for loop with range and collection data type.

#step1 - taking the input from the user

#step2 - getting the ele from the loop
#ele in v ('h' in 'aeiouAEIOU')
#if the element is present in the vowels the c condition is false
#the c value is 0

#iteration 2 - getting a ele from the loop
#getting the ele form the loop, check the if condition
#ele in v ('a' in 'aeiouAEIOU')
#if the element is present in the vowels the c condition is true
#the c value is 1

#iteration 3 - getting a ele from the loop
#getting the ele form the loop, check the if condition
#ele in v ('i' in 'aeiouAEIOU')
#if the element is present in the vowels the c value is true
#the c value is 2

#step4 - end the for loop
#print the c value how many vowels are present in the string c value is 1.

s = input()
c = 0
v = 'aeiouAEIOU'
#step2 - getting the ele from the loop
for ele in s:
    if ele in v:
        c += 1
print(c)
