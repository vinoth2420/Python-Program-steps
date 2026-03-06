#write a program to print the sum of first n number.

#step1 - taking input from the user as 4

#step2 - sum of the given number, if there is not giving the number to by the user we assuming the summ value is 0.

#step3 - creating a for loop with range.

#iteration 1 - getting a number form the range of loop.
#add the value of summ it is 0 in the range
#the num is 1 the ending range is 4 it is inside the range, it is summ the value to summ.
#summ=summ+num
#now the summ value is 1.

#iteration 1 - getting a number form the range of loop.
#add the value of summ it is 1 in the range
#the num is 2 the ending range is 4 it is inside the range, it is summ the value to summ.
#summ=summ+num
#now the summ value is 3.

#iteration 1 - getting a number form the range of loop.
#add the value of summ it is 3 in the range
#the num is 3 the ending range is 4 it is inside the range, it is summ the value to summ.
#summ=summ+num
#now the summ value is 6.

#iteration 1 - getting a number form the range of loop.
#add the value of summ it is 6 in the range
#the num is 4 the ending range is 4 it is inside the range, it is summ the value to summ.
#summ=summ+num
#now the summ value is 10.

#step5 - ending the for loop with range.

#step6 - print the value of summ of 4 is 9.

num = int(input())
summ = 0
for i in range(1, num + 1):
    summ = summ + i
print(summ)
