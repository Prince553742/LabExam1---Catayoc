def palindrome():
    word = input("Input a Word")
    result = word == word[::-1]
    print(f"The word {word} is: {result}")

def binary():
    num = input("Input a Number")
    if num.isdigit():
        print(f"The Number {num} is: {bin(int(num))[2:] == bin(int(num))[2:][::-1]}")

choice = int(input("[1] Input a Word \n[2] Input a Number \nChoice: "))
if choice == 1:
    palindrome()
elif choice == 2:
    binary()
else: print("Invalid Choice, Pls try again! ")

