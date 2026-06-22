try:
    num=int(input("enter a number:"))
    print("the number entered by user is",num)
except ValueError as ex:
    print("exception",ex)