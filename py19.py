#write a program to print the indiudial digits of given number
#step1 - take input from the user n=456
#step2 - create a variable for the summ operation summ=0
#step3 - create a dummy variable to assign the value of the n variable
#step4 - create a while loop

#iteration1 - check the condition dummy>0 (456>0) it is true
#performe the operation rem=dummy%10 (rem=456%10) = (6)
#summ+=rem (summ=summ+rem) = summ=0+6
#update the dummy value dummy//=10 (456=456//10) = (45)

#iteration1 - check the condition dummy>0 (45>0) it is true
#performe the operation rem=dummy%10 (rem=45%10) = (5)
#summ+=rem (summ=summ+rem) = summ=6+5 =11
#update the dummy value dummy//=10 (45=45//10) = (4)

#iteration1 - check the condition dummy>0 (4>0) it is true
#performe the operation rem=dummy%10 (rem=4%10) = (4)
#summ+=rem (summ=summ+rem) = summ=11+4 = 15
#update the dummy value dummy//=10 (4=4//10) = ()

#there is no updation value the loop will end
#print the summ of the value summ=15

n=int(input())
summ=0
dummy=n
while dummy>0:
    rem=dummy%10
    summ+=rem
    dummy//=10
print(summ)
