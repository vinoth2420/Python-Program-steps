#write a program to find sum of even digits present in odd index position
#step1 - take input from the user s=input() (s='pv2420')
#step2 - take summ variable for perform the summ operation (summ=0) we assuming the summ value is 0
#step3 - create the for loop with range and collection data type
#step4 - getting the ele from the loop condition (for ip in rnage(len(s))):)

#iteration1 - the getting ele is go check the if condition (ip%2!=0) = (0%2!=0)
#if the condition is true it will check the another if condition (s[ip].isdigit()) = ('p'.isdigit()) it is not digit 
#if the ele is digit then only go to the another if condition (s[ip]%2==0) = ('p'%2==0) this operation is not possible
#it will check the given number is even  it is even summ operation is perform
#summ+=int(s[ip]) = (summ=0+'p') not possible

#iteration2 - the getting ele is go check the if condition (ip%2!=0) = (1%2!=0)
#if the condition is true it will check the another if condition (s[ip].isdigit()) = ('v'.isdigit()) it is not digit 
#if the ele is digit then only go to the another if condition (s[ip]%2==0) = ('v'%2==0) this operation is not possible
#it will check the given number is even  it is even summ operation is perform
#summ+=int(s[ip]) = (summ=0+'v') not possible

#iteration3 - the getting ele is go check the if condition (ip%2!=0) = (2%2!=0) in the condition is false
#if the condition is true it will check the another if condition (s[ip].isdigit()) = (2.isdigit()) it is digit 
#if the ele is digit then only go to the another if condition (s[ip]%2==0) = ('2'%2==0) this operation is possible
#it will check the given number is even  it is even summ operation is perform
#summ+=int(s[ip]) = (summ=0+2) possible but  the condition is false

#iteration4 - the getting ele is go check the if condition (ip%2!=0) = (3%2!=0) in the condition is true
# #if the condition is true it will check the another if condition (s[ip].isdigit()) = (4.isdigit()) it is digit 
#if the ele is digit then only go to the another if condition (s[ip]%2==0) = (4%2==0) this operation is possible
#it will check the given number is even  it is even summ operation is perform
#summ+=int(s[ip]) = (summ=0+4) possible the summ value is (summ=4)

#iteration5 - the getting ele is go check the if condition (ip%2!=0) = (4%2!=0) in the condition is false
#if the condition is true it will check the another if condition (s[ip].isdigit()) = (2.isdigit()) it is digit 
#if the ele is digit then only go to the another if condition (s[ip]%2==0) = ('2'%2==0) this operation is possible
#it will check the given number is even  it is even summ operation is perform
#summ+=int(s[ip]) = (summ=4+2) possible but the condition is false

#iteration6 - the getting ele is go check the if condition (ip%2!=0) = (5%2!=0) in the condition is true
#if the condition is true it will check the another if condition (s[ip].isdigit()) = (0.isdigit()) it is digit 
#if the ele is digit then only go to the another if condition (s[ip]%2==0) = ('0'%2==0) this operation is possible
#it will check the given number is even  it is even summ operation is perform
#summ+=int(s[ip]) = (summ=4+0) possible the summ value is (summ=4)

#end the for loop
#print the summ value (summ=4)

s=input()
summ=0
for ip in range(len(s)):
    if ip%2!=0:
        if s[ip].isdigit():
            if int(s[ip])%2==0:
                summ+=int(s[ip])
print(summ)





