print("this is lcm and gcd")
num1 = int(input("Enter the number : "))
num2 = int(input("Enter the number : "))
a ,b = num1, num2
print("#####GCD#####")
while b:
    a, b = b, a % b

gcd = a
print("#### The GCD is :" ,gcd)
print("  ")
print("***** LCM *****")
lcm = (num1 * num2)//gcd
print("***** The LCM is :" ,lcm)