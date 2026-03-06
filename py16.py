#write a program to swap the value in the list
#step1 - take input from the user (l=eval(input())) = l[11,22,33,44]
#step2 - create a for loop with range 
#step3 - getting the ele in the for loop

#iteration1 - getting ele from the for loop (for ip in range(0,len(l),2))
#the updation value is 2
#after getting the ele it will go to perform the operation (l[ip],l[ip+1]=l[ip+1],[ip]) = (11,22=22,11)
#it change the position of the two numbers [11,22,33,44]=[22,11,33,44]

#iteration2 - getting ele from the for loop (for ip in range(0,len(l),2))
#the updation value is 2
#after getting the ele it will go to perform the operation (l[ip],l[ip+1]=l[ip+1],[ip]) = (33,44=44,33)
#it change the position of the two numbers [11,22,33,44]=[22,11,44,33]

#end the for loop
#print the current value of l (print(l))

l=eval(input())
for ip in range(0,len(l),2):
    l[ip],l[ip+1]=l[ip+1],l[ip]
print(l)


