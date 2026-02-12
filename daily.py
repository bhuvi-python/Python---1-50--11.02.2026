# #1.Display the largest digit present in a given number.
# num = int(input("Enter a number: "))

# largest = 0

# while num > 0:
#     digit = num % 10   # Get last digit
    
#     if digit > largest:
#         largest = digit
    
#     num = num // 10    # Remove last digit

# print("Largest digit is:", largest)

# #2.Show the product of all digits in a number.
# num = int(input("Enter a number: "))

# product = 1

# while num > 0:
#     digit = num % 10      # Get last digit
#     product = product * digit
#     num = num // 10       # Remove last digit

# print("Product of digits:", product)
 
# #3.Determine whether the last digit of a number is odd.
# num = int(input("Enter a number: "))

# last_digit = num % 10

# if last_digit % 2 != 0:
#     print("The last digit is odd.")
# else:
#     print("The last digit is even.")

# #4.Print the first 10 multiples of a given value.
# num=int(input("Enter the number"))
# i=1
# while i<=10:
#     value=num*i
#     print(value)
#     i=i+1

# #5.Identify whether a number lies outside the range 100–200.
# num=int(input("Enter the number"))
# if num<100 or num>200:
#     print("Number outside the range")
# else:
#     print("Number inside the range")

# #6.Extract and print the first digit of a number.
# num = int(input("Enter the number: "))

# while num >= 10:
#     num = num // 10

# print("First digit:", num)

# #7.Convert total minutes into hours and remaining minutes.
# time=int(input("Enter the time in mintues:  "))
# hour=time//60  
# minute=time%60
# print(f"{hour} hour(s) and {minute} minute(s)")

# #8.Check whether two entered numbers share the same last digit.
# num1 = int(input("Enter a number1: "))
# num2 = int(input("Enter a number2: "))

# digit1=num1%10
# digit2=num2%10
# if digit1==digit2:
#     print("Two numbers of last digits are same")
# else:
#      print("Two numbers of last digits are  not same")

# #9.Calculate the difference between the square and cube of a number.
# num1 = int(input("Enter a number: "))
# square=num1**2
# cube=num1**3
# diff=cube-square
# print("difference between the square and cube of a number is ",diff)

# #10.Determine whether a number is divisible by both 6 and 8
# num = int(input("Enter a number: "))
# if num%6==0 and num%8==0 :
#    print(f"{num} is divisible by both 6 and 8")
# else:
#     print(f"{num} is not divisible by both 6 and 8")

##11.Display all numbers from 1 to N that are divisible by 3.
# num = int(input("Enter a number: "))
# i=1
# while i<=num :
#     if i%3==0:
#         print(i)
#     i=i+1

# #12.Print numbers between two given limits.
# num1 = int(input("Enter a starting number: "))
# num2 = int(input("Enter a  ending number: "))
# while num1 <= num2 :
#     print(num1)
#     num1=num1+1


# #13.Count how many digits in a number are greater than 5.  
# num = int(input("Enter a number: "))
# count = 0

# while num > 0:
#     digit = num % 10   # get last digit
    
#     if digit > 5:
#         count += 1
    
#     num = num // 10    # remove last digit

# print("Count of digits greater than 5:", count)

# #14.Reverse a three-digit number only.
# num = int(input("Enter a number: "))
# if 100<=num and num<=999 :
#     digit1 = num % 10          # last digit
#     digit2 = (num // 10) % 10  # middle digit (// - divide)(%-remainder)
#     digit3 = num // 100        # first digit
    
#     reverse = digit1 * 100 + digit2 * 10 + digit3
#     print("Reversed number:", reverse)
# else:
#     print("Please enter a valid three-digit number.")  

# #15.Identify whether a number contains the digit 7. 
# num = input("Enter number: ")

# if '7' in num:
#     print("Contains 7")
# else:
#     print("Does not contain 7")

#16.Print numbers from N to 100.
# ===============================
# Tasks 16–50 Python Solutions
# ===============================

# # 16. Print numbers from N to 100.
# n = int(input("16.Enter N: "))
# for i in range(n, 101):
#     print(i, end=" ")
# print("\n")

# # 17. Numbers between 1–50 not divisible by 4
# print("17.", [i for i in range(1,51) if i%4!=0])

# # 18. Average of three numbers
# a,b,c = map(int,input("18.Enter 3 numbers: ").split())
# print("Average =", (a+b+c)/3)

# # 19. Sum even or odd
# x,y = map(int,input("19.Enter 2 numbers: ").split())
# print("Even" if (x+y)%2==0 else "Odd")

# # 20. Perfect square check
# num=int(input("20.Enter number: "))
# print("Perfect Square" if int(num**0.5)**2==num else "Not Perfect Square")

# # 21. Convert string to lowercase without .lower()
# s=input("21.Enter text: ")
# res=""
# for ch in s:
#     if 'A'<=ch<='Z':
#         res+=chr(ord(ch)+32)
#     else:
#         res+=ch
# print(res)

# # 22. Count spaces
# print("22.Spaces:", s.count(" "))

# # 23. Replace 'a' with '@'
# print("23.", s.replace('a','@'))

# # 24. ASCII value of char
# ch=input("24.Enter char: ")
# print(ord(ch))

# # 25. ASCII to character
# val=int(input("25.Enter ASCII: "))
# print(chr(val))

# # 26. Count numbers 1–150 divisible by 5 and 7
# print("26.", len([i for i in range(1,151) if i%5==0 and i%7==0]))

# # 27. Numbers 1–200 ending with 3
# print("27.", [i for i in range(1,201) if i%10==3])

# # 28. Sum of odd numbers 1–100
# print("28.", sum(i for i in range(1,101) if i%2!=0))

# # 29. Count numbers 1–100 having more than one digit
# print("29.", len([i for i in range(1,101) if i>9]))

# # 30. Two-digit numbers whose digits sum to 9
# print("30.", [i for i in range(10,100) if sum(map(int,str(i)))==9])

# # 31. Two-digit numbers where both digits even
# print("31.", [i for i in range(10,100) if all(int(d)%2==0 for d in str(i))])

# # 32. Count how many times digit 5 appears
# num=input("32.Enter number: ")
# print(num.count('5'))

# # 33. Remove vowels
# text=input("33.Enter string: ")
# print("".join(ch for ch in text if ch.lower() not in "aeiou"))

# # 34. Count words >3 letters
# sentence=input("34.Enter sentence: ").split()
# print(sum(1 for w in sentence if len(w)>3))

# # 35. Extract numeric characters
# mix=input("35.Enter mixed string: ")
# print("".join(ch for ch in mix if ch.isdigit()))

# # 36. Greater of two numbers
# def greater(a,b):
#     return a if a>b else b

# # 37. String ends with digit
# def ends_digit(s):
#     return s[-1].isdigit()

# # 38. Sum of digits
# def digit_sum(n):
#     return sum(int(d) for d in str(n))

# # 39. Swap first & last characters
# def swap(s):
#     if len(s)<2: return s
#     return s[-1]+s[1:-1]+s[0]

# # 40. Count consonants
# def consonants(s):
#     return sum(1 for ch in s.lower() if ch.isalpha() and ch not in "aeiou")

# 41. Accept numbers until 0, print total
total=0
while True:
    n=int(input("41.Enter number (0 to stop): "))
    if n==0: break
    total+=n
print("Total:",total)

# 42. Simple interest menu
while True:
    print("\n42.1.Calculate SI  2.Exit")
    ch=input("Choice: ")
    if ch=="1":
        p,r,t=map(float,input("Enter P R T: ").split())
        print("SI =", (p*r*t)/100)
    else:
        break

# 43. Only uppercase check
def is_upper(s):
    return all(ch.isupper() for ch in s if ch.isalpha())

# 44. Multiples of 11 between 1–100
print("44.", len([i for i in range(1,101) if i%11==0]))

# 45. Numbers whose square <500
i=1
print("45.", end=" ")
while i*i<500:
    print(i,end=" ")
    i+=1
print()

# 46. Password validator
pwd=input("46.Enter password: ")
print("Valid" if len(pwd)>=6 and any(c.isdigit() for c in pwd) else "Invalid")

# 47. Alternate characters
st=input("47.Enter string: ")
print(st[::2])

# 48. Smallest digit
def smallest_digit(n):
    return min(int(d) for d in str(n))

# 49. Count numbers 1–300 ending with 2
print("49.", len([i for i in range(1,301) if i%10==2]))

# 50. Password loop
correct="python123"
while True:
    p=input("50.Enter password: ")
    if p==correct:
        print("Access Granted")
        break
    else:
        print("Wrong password")


 
    
     
