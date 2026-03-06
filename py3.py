#write a program to check how many integers are present in given list.

#step1 - taking input from the user as l = [1,2,3]

#step2 - how many integers are present in the given list we take value as i = 0 for assuming there is no integer value in the list

#step3 - creating a for loop with collection data type loop will start

#Iteration 1 - getting a element from the string by the use of for loop
#check the if condition the list of element is integer or not
#if the element is int, if the element is integer then i value is i+1
#the value is i=1

#Iteration 2 - getting a element from the string by the use of for loop
#check the if condition the list of element is integer or not
#if the element is int, if the element is integer then i value is i+1
#the value is i=2

#Iteration 3 - getting a element from the string by the use of for loop
#check the if condition the list of element is integer or not
#if the element is int, if the element is not integer the i value is not increase
#the value of i = 2

#step4 - ending the for loop collection data type

#step5 - print the value of i is 2 "in the list 3 element there are 2 integer present so the count of i value is 2"

l = eval(input())
i = 0
for ele in l:
    if type(ele) == int:
        i += 1
print("number of integer in l is :", i)
