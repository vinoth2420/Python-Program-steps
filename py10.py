#write a program to print index position of all the vowels along with value present in given string
#step1 - take input from the user s='hello'
#step2 - create a variable for the vowels v='aeiouAEIOU'
#step3 - create a for loop with range and collection data type
#step4 - start the for loop with range and collection data type

#iteration1 - getting ele from the loop
#check the if condition s[ip] in v ('h' in 'aeiouAEIOU')
#if it is present in the condition,if it is not present in the condition statement exit from the if condition.
#print the statement print(ip,s[ip])

#iteration1 - getting ele from the loop
#check the if condition s[ip] in v ('e' in 'aeiouAEIOU')
#if it is present in the condition,if it is not present in the condition statement exit from the if condition.
#print the statement print(ip,s[ip]) = print(1,e)

#iteration1 - getting ele from the loop
#check the if condition s[ip] in v ('l' in 'aeiouAEIOU')
#if it is present in the condition,if it is not present in the condition statement exit from the if condition.
#print the statement print(ip,s[ip])

#iteration1 - getting ele from the loop
#check the if condition s[ip] in v ('l' in 'aeiouAEIOU')
#if it is present in the condition,if it is not present in the condition statement exit from the if condition.
#print the statement print(ip,s[ip])

#iteration1 - getting ele from the loop
#check the if condition s[ip] in v ('o' in 'aeiouAEIOU')
#if it is present in the condition,if it is not present in the condition statement exit from the if condition.
#print the statement print(ip,s[ip]) = print(4,o)

#step5 - end the loop condition is finish

s=input()
v='aeiouAEIOU'
for ip in range(len(s)):
    if s[ip] in v:
        print(ip,s[ip])




