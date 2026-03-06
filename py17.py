#write a program to reverse the given string
#step1 - take input from the user s=input() (s='vinoth')
#stpe2 - take rev as a varibale for assigning the reverse value to the varibale (v='')
#step3 - create a for loop with range

#iteration1 - getting ele from the for loop (for ip in range(len(s)-1,-1,-1))
#after getting the ele from the loop perform the operation (rev+=s[ip]) now the s[ip] is 'h' 
#rev+=s[ip] = rev=''+'h' =(rev='h')

#iteration2 - getting ele from the for loop (for ip in range(len(s)-1,-1,-1))
#after getting the ele from the loop perform the operation (rev+=s[ip]) now the s[ip] is 't' 
#rev+=s[ip] = rev='h'+'t' =(rev='ht')

#iteration3 - getting ele from the for loop (for ip in range(len(s)-1,-1,-1))
#after getting the ele from the loop perform the operation (rev+=s[ip]) now the s[ip] is 'o' 
#rev+=s[ip] = rev='ht'+'o' =(rev='o')

#iteration4 - getting ele from the for loop (for ip in range(len(s)-1,-1,-1))
#after getting the ele from the loop perform the operation (rev+=s[ip]) now the s[ip] is 'n' 
#rev+=s[ip] = rev='hto'+'n' =(rev='n')

#iteration5 - getting ele from the for loop (for ip in range(len(s)-1,-1,-1))
#after getting the ele from the loop perform the operation (rev+=s[ip]) now the s[ip] is 'i' 
#rev+=s[ip] = rev='hton'+'i' =(rev='i')

#iteration6 - getting ele from the for loop (for ip in range(len(s)-1,-1,-1))
#after getting the ele from the loop perform the operation (rev+=s[ip]) now the s[ip] is 'v' 
#rev+=s[ip] = rev='htoni'+'v' =(rev='v')

#rev value is now (rev='htoniv')
#end the for loop

#one type with function
s=input()
print(s[::-1])

#one type with method logic use for +ve index position
s1=input()
rev1=''
for ip in range(len(s1)-1,-1,-1):
    rev1+=s1[ip]
print(rev1)

#one type with method logic use for -ve index position
s2=input()
rev2=''
for ip in range(-1,-(len(s)+1),-1):
    rev2+=s2[ip]
print(rev2)
