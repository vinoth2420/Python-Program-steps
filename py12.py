#write a program to print how many consonats are present in even index positions of a given string.
#step1 - takeing inpu from the user s='hello'
#step2 - count the value c , if the consonats are present the c value get increase
#step3 - careate a varibale for the vowels v='aeiouAEIOU'
#step4 - create the for loop range and collection
#step5 - getting the element from the user (for ip in range(len(s)))

#iteration1 - check the if condition  ele.isalpha() ('h'.isalpha())
#if it is true check the another if condition ele not in v ('h' not in 'aeiouAEIOU')
#check the another if condition the index position ip is even or not (ip%2==0)
#if the element is not present in the string count the value of c (c=1)

#iteration2 - check the if condition  ele.isalpha() ('e'.isalpha())
#if it is true check the another if condition ele not in v ('e' not in 'aeiouAEIOU')
#in that case if the ele is present in the varibale of v not enter to the another if condition
#check the another if condition the index position ip is even or not (ip%2==0)
#if the element is not present in the string count the value of c (c=1)

#iteration3 - check the if condition  ele.isalpha() ('l'.isalpha())
#if it is true check the another if condition ele not in v ('l' not in 'aeiouAEIOU')
#check the another if condition the index position ip is even or not (ip%2==0)
#if the element is not present in the string count the value of c (c=2)

#iteration4 - check the if condition  ele.isalpha() ('l'.isalpha())
#if it is true check the another if condition ele not in v ('l' not in 'aeiouAEIOU')
#check the another if condition the index position ip is even or not (ip%2==0)
#if the element is not present in the string count the value of c (c=3)

#iteration5 - check the if condition  ele.isalpha() ('o'.isalpha())
#if it is true check the another if condition ele not in v ('o' not in 'aeiouAEIOU')
#in that case if the ele is present in the varibale of v not enter to the another if condition
#check the another if condition the index position ip is even or not (ip%2==0)
#if the element is not present in the string count the value of c (c=1)

#end the loop condition
#print the count value of c (c=3)

s=input()
c=0
v='aeiouAEIOU'
for ip in range(len(s)):
    if s[ip].isalpha():
        if s[ip] not in v:
            if ip%2==0:
                c+=1
print(c)

