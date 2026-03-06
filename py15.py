#write a program to find how many odd digits are present in even index position of given string
#step1 - take input from the user s=input() (s=v2165)
#step2 - take c as a variable for count the odd digits are present in even index position of the string (c=0)
#step3 - create a for loop with range and collection data type
#step4 - getting element from the for loop

#iterationa1 - get the element from the for loop (for ip in range(len(s))
#after get the element is check the if condition (s[ip].isdigit()) = ('v'.isdigit()) this condition is false
#if it is true it will check the another if condition (ip%2==0) = (0%2==0) 
#if it is true it will go the another if condition to check (s[ip]%2!=0) = ('v'%2!=0) this not possible
#the count value not change (c=0)

#iterationa2 - get the element from the for loop (for ip in range(len(s))
#after get the element is check the if condition (s[ip].isdigit()) = ('2'.isdigit()) this condition is true
#if it is true it will check the another if condition (ip%2==0) = (1%2==0) this condition is false 
#if it is true it will go the another if condition to check (s[ip]%2!=0) = ('2'%2!=0) this is possible , but the condition is false
#the count value not change (c=0)

#iterationa3 - get the element from the for loop (for ip in range(len(s))
#after get the element is check the if condition (s[ip].isdigit()) = ('1'.isdigit()) this condition is true
#if it is true it will check the another if condition (ip%2==0) = (2%2==0) this condition is true
#if it is true it will go the another if condition to check (s[ip]%2!=0) = ('1'%2!=0) this is possible 
#the count value  change (c=1)

#iterationa4 - get the element from the for loop (for ip in range(len(s))
#after get the element is check the if condition (s[ip].isdigit()) = ('6'.isdigit()) this condition is true
#if it is true it will check the another if condition (ip%2==0) = (3%2==0) this condition is false 
#if it is true it will go the another if condition to check (s[ip]%2!=0) = ('6'%2!=0) this is possible , but the condition is false
#the count value not change (c=1)

#iterationa5 - get the element from the for loop (for ip in range(len(s))
#after get the element is check the if condition (s[ip].isdigit()) = ('5'.isdigit()) this condition is true
#if it is true it will check the another if condition (ip%2==0) = (4%2==0) this condition is false 
#if it is true it will go the another if condition to check (s[ip]%2!=0) = ('5'%2!=0) this is possible , but the condition is false
#the count value change (c=2)

#end the for loop condition
#print the count value (c=2)

s=input()
c=0
for ip in range(len(s)):
    if s[ip].isdigit():
        if ip%2==0:
            if int(s[ip])%2!=0:
                c+=1
print(c)
