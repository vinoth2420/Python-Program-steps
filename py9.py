#write a program to print index position of all the vowels along with the value present in given string.
#step1 - take input from the user s='hai'
#step2 - create a varibale for the vowels v='aeiouAEIOU'
#step3 - create a for loop with range and collection data type
#step4 - start the loop

#iteration1 - getting element from the for loop (for ip in range (len(s)):)
#check the if condition (s[ip] in v ) = ('h' in 'aeiouAEIOU')
#if it is not present in the given condition , not print the statement (print(ip,s[ip])

#iteration2 - getting element from the for loop (for ip in range (len(s)):)
#check the if condition (s[ip] in v ) = ('a' in 'aeiouAEIOU')
#if it is present in the given condition , print the statement (print(ip,s[ip]) = (print(1,a))

#iteration3 - getting element from the for loop (for ip in range (len(s)):)
#check the if condition (s[ip] in v ) = ('i' in 'aeiouAEIOU')
#if it is present in the given condition , print the statement (print(ip,s[ip]) = (print(2,i))

#step5 - end the for loop condition

s=input()
v='aeiouAEIOU'
for ip in range (len(s)):
    if s[ip] in v:
        print(ip,s[ip])
