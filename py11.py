#write a program to print how many consonants are present in given string.
#step1 - take input from the user s='hello'
#step2 - count the value if the value of the string contain the consonants then count the value c=0
#step3 - create a variable v to assign the for the vowels v='aeiouAEIOU'
#step4 - create a for loop collection data type
#step5 - getting element from the loop

#iteration1 - check the if condition  ele.isalpha() ('h'.isalpha())
#if it is true check the another if condition ele not in v ('h' not in 'aeiouAEIOU')
#if the element is not present in the string count the value of c (c=1)

#iteration2 - check the if condition  ele.isalpha() ('e'.isalpha())
#if it is true check the another if condition ele not in v ('e' not in 'aeiouAEIOU')
#if the element is present in the string not count the value of c (c=1)

#iteration3 - check the if condition  ele.isalpha() ('h'.isalpha())
#if it is true check the another if condition ele not in v ('l' not in 'aeiouAEIOU')
#if the element is not present in the string count the value of c (c=2)

#iteration4 - check the if condition  ele.isalpha() ('h'.isalpha())
#if it is true check the another if condition ele not in v ('l' not in 'aeiouAEIOU')
#if the element is not present in the string count the value of c (c=3)

#iteration5 - check the if condition  ele.isalpha() ('h'.isalpha())
#if it is true check the another if condition ele not in v ('o' not in 'aeiouAEIOU')
#if the element is not present in the string count the value of c (c=3)

#step6 - end the loop
#step7 - print the value of c (c=3)

s=input()
c=0
v='aeiouAEIOU'
for ele in s:
    if ele.isalpha():
        if ele not in v:
            c+=1
print(c)




