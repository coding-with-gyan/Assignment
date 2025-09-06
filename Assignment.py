# question =>1 write a program to print the following pattern
"""
* * * * * 
* * * * * 
* * * * * 
* * * * * 
* * * * *
"""

n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()






# question =>2 write a program to print the following pattern
"""
* 
* * 
* * * 
* * * * 
* * * * *
"""

n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()




# question =>3 write a program to print the following pattern
"""
* * * * * 
* * * * 
* * * 
* *
"""

n=int(input("enter the number: "))
for i in range(n,1,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()





# question =>4 write a program to print the following pattern
"""
* 
* * 
* * * 
* * * * 
* * * * * 
"""

n=int(input("enter the number: "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()





#question =>5 write a program to print the following pattern
"""
* * * * * 
* * * * 
* * * 
* * 
*
"""

n=int(input("enter the number: "))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()





#question =>6 write a program to print the following pattern
"""
* * * * * 
* * 
* * 
* * 
* * * * *
"""

n=int(input("enter the number of rows: "))
for i in range(1, n + 1):
    if i == 1 or i == n:
        print("* " * 5)
    else:
        print("* *")





# question =>7 write a program to print the following pattern
"""
* * 
* * 
* 
* * 
* *
"""

n=int(input("enter the number of rows: "))
for i in range(1, n + 1):
    if i == 3:
        print("*")
    else:
        print("* *")





# question =>8 write a program to print the following pattern
"""
* 
* * * 
* * * * * 
* * * * * * * 
* * * * * * * * *
"""

n=int(input("enter the number of rows: "))
for i in range(1, n + 1):
    print("* " * (2*i-1))





#question =>9 write a program to print the following pattern
"""
* * * * * * * * * 
* * * * * * * 
* * * * * 
* * * 
*
"""

n=int(input("enter the number of rows: "))
for i in range(n, 0, -1):
    print("* " * (2*i-1))





# question =>10 write a program to print the following pattern
"""
* 
* * 
* * * 
* * * * 
* * * * * 
"""

n=int(input("enter the number of rows: "))
for i in range(1, n + 1):
    print("* " * i)





#question =>11 write a program to print the following pattern
"""
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
* 
"""

n=int(input("enter the number of rows: "))
for i in range(1, n + 1):
    print("* " * i)
for i in range(n-1, 0, -1):
    print("* " * i)






# question =>12 write a program to print the following pattern
"""
* * * * * 
* * * * 
* * * 
* * 
* 
* * 
* * * 
* * * * 
* * * * *
"""

n=int(input("enter the number of rows: "))
for i in range(n, 0, -1):
    print("* " * i)
for i in range(2, n + 1):
    print("* " * i)





# question =>13 write a program to print the following pattern
"""
* * * * * 
* * * * 
* * * 
* * 
* 
* * 
* * * 
* * * * 
* * * * *
"""

n=int(input("enter the number of rows: "))
for i in range(n, 0, -1):
    print("* " * i)
for i in range(2, n + 1):
    print("* " * i)





