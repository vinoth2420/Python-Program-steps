#write a program to print the indiudial digits of given number
#step1 - take input from the user n=456
#step2 - create a dummy variable to assign the value of the n variable
#step3 - print the n value before enter in the while loop
#step4 - create a while loop

#iteration1 - check the condition dummy>0 (456>0) it is true
#performe the operation rem=dummy%10 (rem=456%10) = (6)
#print the rem value
#update the dummy value dummy//=10 (456=456//10) = (45)

#iteration1 - check the condition dummy>0 (45>0) it is true
#performe the operation rem=dummy%10 (rem=45%10) = (5)
#print the rem value
#update the dummy value dummy//=10 (45=45//10) = (4)

#iteration1 - check the condition dummy>0 (4>0) it is true
#performe the operation rem=dummy%10 (rem=4%10) = (4)
#print the rem value
#update the dummy value dummy//=10 (4=4//10) = ()

#there is no updation value the loop will end
#print the value of n after the loop n=456

n=int(input())
dummy=n
print('n value before loop',n)
while dummy>0:
    rem=dummy%10
    print(rem)
    dummy//=10
print('n value after loop',n)
