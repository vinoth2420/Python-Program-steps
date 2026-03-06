#write a program to print the indiudial digits of given number is make reverse
#step1 - take input from the user n=456
#step2 - create a variable for the rev=0
#step3 - create a dummy variable to assign the value of the n variable
#step4 - create a while loop

#iteration1 - check the condition dummy>0 (456>0) it is true
#performe the operation rem=dummy%10 (rem=456%10) = (6)
#rev=rev*10+rem (rev=0*10+6) rev=6
#update the dummy value dummy//=10 (456=456//10) = (45)

#iteration1 - check the condition dummy>0 (45>0) it is true
#performe the operation rem=dummy%10 (rem=45%10) = (5)
#rev=rev*10+rem (rev=6*10+5) rev=60+5 rev=65
#update the dummy value dummy//=10 (45=45//10) = (4)

#iteration1 - check the condition dummy>0 (4>0) it is true
#performe the operation rem=dummy%10 (rem=4%10) = (4)
#rev=rev*10+rem (rev=65*10+4) rev=650+4 rev=654
#update the dummy value dummy//=10 (4=4//10) = ()

#there is no updation value the loop will end
#print the rev value rev=654

n=int(input())
dummy=n
rev=0
while dummy>0:
    rem=dummy%10
    rev=rev*10+rem
    dummy//=10
print(rev)
