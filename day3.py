# #Q given an array containing both positive and negative numbers .rearrange them in alternating fashion
# a = [-1,2,-3,4,5,-6]
# n = []
# p = []
# for i in a:
#     if i < 0:
#         n.append(i)
#     else:
#         p.append(i)

# result = []
# for n, p in zip(n, p):
#     result.append(n)
#     result.append(p)

# print(result)

#
# my_dict = {
#     101: "John",
#     102: "Alice",
#     103: "Bob",
#     "104": "Eve",
#     "105": "Charlie",
#     106: "David",
#     101: "Blake",
#     104: "William"
# }
# # print(my_dict)

        
# #with the help of key we have to print the value of the key
# a= my_dict[102]
# print(a) #Alice


# #we will replace old value by new value
# my_dict[101] = "peter"
# print(my_dict) #{101: 'peter', 102: 'Alice', 103: 'Bob', '104': 'William', '105': 'Charlie', 106: 'David'}

#only print the keys of the dictionary
# for x in my_dict :
#     print(x) #101 102 103 104 105 106

# #only print values of the dictionary
# for x in my_dict.values(  ) :
#     print(x) #peter Alice Bob William Charlie David
    
# # printing ke and values both 
# for x,y in my_dict.items() :
#     print(x,"  ",y) #101    peter  


# #if i have to ad new key and value pair in the dictionary
# my_dict["mobile_no"] = 1234567890

# print(my_dict) #{101: 'peter', 102: 'Alice', 103: 'Bob', '104': 'William', '105': 'Charlie', 106: 'David', 'mobile_no': 1234567890}


# #what will be the output of the below code
# a= {(1,2):1 ,(2,3):2 ,(3,4):3,(4,5):3}

# print(a[(4,5)]) #3

# # #what will be the output of the below code
# a = {'a':1,'b':2,'c':3,'d':4}
# print(a['a','b']) #error

#
# arr = {}
# arr[1] = 1
# arr['1'] = 2
# arr[1] += 1

# sum = 0
# for i in arr:
#     sum += arr[i]
# print(sum) #4



 
# my_dict = {}
# my_dict[1] = 1
# my_dict['1'] = 2
# my_dict[1.0] = 4
# print(my_dict)
# sum = 0
# for i in my_dict:
#     sum += my_dict[i]
# print(sum) #6



# my_dict = {}
# my_dict[1,2,4] = 8
# my_dict[4,2,1] = 10
# my_dict[1,2] = 12
# sum =0
# for i in my_dict:
#     sum += my_dict[i]
# print(sum) #30
# print(my_dict) #{(1, 2, 4): 8, (4, 2, 1): 10, (1, 2): 12}



# box ={}
# jars = {}
# crates = {}
# box['biscuits'] = 3
# jars['jam'] = 4
# crates[box] = box

# print(len(crates[box])) # error because we cannot use unhashable type as a key in dictionary


# dict = {'c':96,'a':97,'b':98}
# for _ in sorted(dict):
#     print(dict[_]) #a b c



# #
# rec = {'Name': 'John', 'Age': 30, 'City': 'New York'}
# r = rec.copy()
# print(id(r))
# print(id(rec))
# print(id(r)== id(rec)) #False

# id1 = id(r)
# del rec 
# rec = {'Name': 'John', 'Age': 30, 'City': 'New York'}
# id2 = id(rec)
# print(id1 == id2) #False


# #Q  write a function to find the key with the maximum value in a dictionary
# a = {"X": 20 ,"Y":10,"z":30}
# max_value = float('inf')
# key = None
# for i in a:
#     if a[i] < max_value:
#         max_value = a[i]
        
#         key = i
# print(max_value)
# print(key)

# #if we want to represent the binary data like images ,videos etc we can use dictionary to store the data in key value pair
# mydict = {
#     101:"prashant",
#     "professional":"programmer",
#     "empid": 12345,
    
# }

# mydict.pop(101) #it will remove the key value pair from the dictionary
# print(mydict) #{101: 'prashant', 'professional': 'programmer



# #nested for loop
# for i in range(1,4):# outer loop => row's
#     for j in range(1,4):#inner loop => column's
#         print(i,end=" ") 
#     print()
# #1 1 1
# #2 2 2     
# #3 3 3


# n=int(input("Enter the number of rows: "))
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(i,end=" ")
#     print()

# n = int(input("Enter the number of rows: "))
# for i in range(1, n+1):
#     for j in range(1, 1+i):
#         print(chr(64+i),end=" ")
#     print()


# n= int(input("Enter the number of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+2-i):
#         print("*",end=" ")
#     print()


# n= int(input("Enter the number of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+2-i):
#         print(chr(64+j),end=" ")
#     print()
    

# __________________________________________________________________________________
# import time
# n = int(input("Enter the number of rows: "))
# for i in range(1, n+1):
#     for j in range(1, n+2-i):
#         time.sleep(2)
#         print(n+1-i,end=" ")
#     print()

# #___________________________________________________________________________________

# import time
# n = int(input("Enter the number of rows: "))
# for i in range(1, n+1):
#     print(" "*(n-1), end=" ")
#     for j in range(1, n+2-i):
#         time.sleep(2)
#         print("*",end=" ")
#     print()


# ------------------------------------------------------------------------------








