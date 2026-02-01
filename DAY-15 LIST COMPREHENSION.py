# 31-1-2026, DAY-15

# LIST COMPREHENSION

# LIST COMPREHENSION : EVERY LIST COMPREHENSION CAN BE REWRITTEN AS A "FOR LOOP", BUT EVERY "FOR LOOP" CAN NOT BE REWRITTEN IN LIST COMPREHENSION.

'''a=["codegnan","python","course"]'''

#["CODEGNAN","PYTHON","COURSE"]

# print(a.upper())  ==> error

'''b=str(a)
c=b.upper()
print("normal",c)'''

'''for i in a:
    print(i.upper(),end=" ")'''

# SYNTAX:
# A = [EXPRESSION FOR VARIABLE IN COLLECTION/RANGE]
# A = [I.UPPER() FOR I IN A]

'''a=[i.upper() for i in a]
print("using list comprehension:",a)'''

# TASK-1:
#a=["vja","vzg","bng"], output:['Vja', 'Vzg', 'Bng']

'''a=["vja","vzg","bng"]
a=[i.title() for i in a]
print(a)

a=["vja","vzg","bng"]
a=[i.capitalize() for i in a]
print(a)'''

# TASK-2:
# a=[1,2,4,5,6,8,12,13], output:[1, 4, 16, 25, 36, 64, 144, 169]

'''a=[1,2,4,5,6,8,12,13]
b=[i*i for i in a]
c=[i**2 for i in a]
d=[pow(i,2) for i in a]
print(b)
print(c)
print(d)'''

# TASK-3:
# if-usage in list-comprehension

'''for i in range(15):
    if i%2==0:
        print(i,end=" ")'''

'''a=[i for i in range(16) if i%2==0] #use condition after range
print("even numbers:",a)

a1=[i**2 for i in range(16) if i%2==0] #use condition after range
print("squares of even numbers:",a1)

b=[i for i in range(16) if i%2!=0] #use condition after range
print("odd numbers:",b)

b1=[i**2 for i in range(16) if i%2==0] #use condition after range
print("squares of odd numbers:",b1)'''

'''a=["apple","mango","banana","kiwi","berry","dragon"]
a=[i for i in a if "a" in i]
print("a words:",a)


a=["apple","mango","banana","kiwi","berry","dragon"]
a=[i for i in a if "a" not in i]
print("a not in words:",a)'''

# TASK-4:

# EVEN NUMBERS SHOULD BE SQUARED

# ODD NUMBERS SHOULD BE MULTIPLY BY 5

# if-elif condition should not be used in list comprehension

# only if-else condition is used in list comprehension

'''a=[i**2 if i%2==0 else i*5 for i in range(21)]
print(a)'''


# TASK-5:

# a=[1,2,3,4,5]; b=[5,4,3,2,1] ==> output:[6,6,6,6,6]

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(len(a))]
d=[a[i]+b[i] for i in range(5)]
print("using len",c)
print("without len",d)'''

# MINI-PROJECT:  ATM APPLICATION




























