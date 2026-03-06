#write a program to print how many times the substring is present in given string
#step1 - take input from the user s=input() (s='hello)
#step2 - take input from the user for the substring s1=input() (s1='l')
#step3 - count the value of the substring how times present in  the string c=0 (assuming there is substring is not present in the given string)
#step4 - create for loop with range and collection data type
#step5 - getting element from the loop (for ip in range (len(s)):)

#iteration1 - get the ele from the for loop check the if condition (if s1==s[ip:ip+len(s):1]:)
#(if s1==s[ip:ip+len(s):1]:) = ('l'==s[o:0+1:1]) = ('l'=='h')
#if the condition is not true ,the count operation is not perform
#the c value is 0 (c=0)

#iteration2 - get the ele from the for loop check the if condition (if s1==s[ip:ip+len(s):1]:)
#(if s1==s[ip:ip+len(s):1]:) = ('l'==s[o:1+1:1]) = ('l'=='e')
#if the condition is not true ,the count operation is not perform
#the c value is 0 (c=0)

#iteration3 - get the ele from the for loop check the if condition (if s1==s[ip:ip+len(s):1]:)
#(if s1==s[ip:ip+len(s):1]:) = ('l'==s[o:2+1:1]) = ('l'=='l')
#if the condition is  true ,the count operation is  perform
#the c value is 0 (c=1)

#iteration4 - get the ele from the for loop check the if condition (if s1==s[ip:ip+len(s):1]:)
#(if s1==s[ip:ip+len(s):1]:) = ('l'==s[o:3+1:1]) = ('l'=='l')
#if the condition is true ,the count operation is perform
#the c value is 0 (c=1)

#iteration5 - get the ele from the for loop check the if condition (if s1==s[ip:ip+len(s):1]:)
#(if s1==s[ip:ip+len(s):1]:) = ('l'==s[o:4+1:1]) = ('l'=='o')
#if the condition is not true ,the count operation is not perform
#the c value is 0 (c=0)

#end the loop condition
#print the count value (c=2)

s=input()
s1=input()
c=0
for ip in range(len(s)):
    if s1==s[ip:ip+len(s1):1]:
        c+=1
print(c)

#another way to use the program
s3=input()
s4=input()
c=0
for ip in range(len(s3)-len(s4)+1):
    if s4==s3[ip:ip+len(s4):1]:
        c+=1
print(c)
