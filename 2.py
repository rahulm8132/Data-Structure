# name = "racecar"
# #       #01234
# #for i in name:#i=0
#  #   print(i) #r a c e r
    
    
# #WAP TO REMOVE DUPLICATES
# newname = ""
# for i in name:
#     if i not in newname:
#         newname = newname + i
# print(name) #racer
# print(newname) #race

# for i in range (1, 11,-1):  
#     print(i) #1 2 3 4 5 6 7 8 9 10
    
# for i in range (10, 0, -2):
#     print(i) #10 8 6 4 2
 
 
# #wAP TO PRINT THE STRING IN REVERSE ORDER   
# name = "mumbai"
# n = len(name)
# print(n) #6
# newname = ""
# for i in range(n-1, -1, -1):
#     print(name[i]) #i=5
    

#  #write a program to check if the given string is palindrome or not
# name = "racecar"
# newname = ""
# print(name) #racecar
# print(name[::-1]) #racecar
# if name == name[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")

# mylist = ["rahul", "masurkar", "python", "programming", "language","vishnu","suresh",]

# print(mylist) #['rahul', 'masurkar', 'python', 'programming', 'language', 'vishnu   ', 'suresh']
# print(mylist[0]) #rahul
# print(mylist[1]) #masurkar
# print(mylist[2]) #python    
# print(mylist[3]) #programming
# print(mylist[-1]) #suresh
# print(mylist[0:3]) #['rahul', 'masurkar', 'python']
# print(mylist[3:]) #['programming', 'language', 'mahesh ', 'suresh']
# print(mylist[:3]) #['rahul', 'masurkar', 'python']
# print(mylist[1:8:2]) #['masurkar', 'programming', 'mahesh ']
# print(mylist[::-1]) #['suresh', 'mahesh ', 'language', 'programming', 'python', 'masurkar', 'rahul']
# print(mylist[:]) #['rahul', 'masurkar', 'python', 'programming', 'language', 'mahesh ', 'suresh']
# print(type(mylist)) #<class 'list'>

# if "vishnu" in mylist:
#     print("present")
# else: 
#     print("not present") 


# print(mylist.append("harsh")) 
# print(mylist) #['rahul', 'masurkar', 'python', 'programming', 'language', 'vishnu   ', 'suresh', 'harsh']


# mylist.insert(2, "java")
# print(mylist) #['rahul', 'masurkar', 'java', 'python

# mylist.remove("java")
# print(mylist)


# newlist = mylist.copy()
# print(newlist) #['rahul', 'masurkar', 'python', 'programming', 'language', 'vishnu   ', 'suresh', 'harsh']


# mylist = [["rahul" ,"masurkar"],["python", "programming",'language'],["language","vishnu","suresh"]]

# print(mylist) #[['rahul', 'masurkar'], ['python', 'programming', 'language'], ['language', 'vishnu', 'suresh']]
# print(mylist[0]) #['rahul', 'masurkar']
# print(mylist[1]) #['python', 'programming', 'language']
# print(mylist[2]) #['language', 'vishnu', 'suresh']
# print(mylist[0][0])
# print(mylist[0][1])
# print(mylist[1][0])
# print(mylist[1][1])
# print(mylist[2][0])
# print(mylist[2][1])
# print(mylist[2][2])

# list1 = ["prashant", "suresh"]
# list2 = ["rahul", "masurkar"]
# print(list1*2) 

# print(list1 + list2) #['prashant', 'suresh', 'prashant', 'suresh', 'rahul', 'masurkar']


# list2.clear()
# print(list2) #[]

# list2 = ["rahul", "masurkar"]
# del list2[1]
# print(list2) #['rahul']


# name = "rahul" #str
# print(name) #rahul
# myname= list(name) #list
# print(myname) #['r', 'a', 'h', 'u', 'l', ' ']


# mylist = ["rahul", "masurkar", "python", "programming", "language","vishnu","suresh",]
# mylist.sort()#reverse=True
# print(mylist) #['language', 'programming', 'python', 'rahul', 'suresh', 'vishnu   ', 'masurkar']
# mylist.sort(reverse=True)
# print(mylist) 

# mylist = [22, 11, 44, 33, 55, 66, 77]
# newlist = mylist 
# print(mylist) #[22, 11, 44, 33, 55, 66, 77]
# print(newlist) #[22, 11, 44, 33, 55, 66, 77]
# mylist.append(88)
# print(id(mylist)) #140432878792448
# print(id(newlist)) #140432878792448

# arr =[[1, 2, 3,13], [4, 5, 6,25], [7, 8, 9,22],[10, 11, 12,14]]

# for i in range(0,4):
#     print(arr[i].pop()) => 13 25 22 14


# arr = [1,2,3,4,5,6]
# for i in range (1,6):
#     arr[i-1] = arr[i]
# for i in range(0,6):
#     print(arr[i] , end=" ") #2 3 4 5 6 6


# fruit_list1 = ["apple", "banana", "grapes", "orange", "kiwi"]
# fruit_list2 = fruit_list1
# fruit_list3 = fruit_list1[:]
# fruit_list2[0] = "mango"
# fruit_list1[1] = "papaya"
# fruit_list3[2] = "watermelon"

# sum = 0
# for ls in (fruit_list1, fruit_list2, fruit_list3):
#    if ls[0 ] == "mango":
#        sum += 1
#        if ls[1] == "papaya":
#            sum += 20
# print(sum) #42

#Q3 what will be the output of the following code snippet?

# a=[1, 2, 3, 4, 5]
# print(a[3:0:-1]) #[4, 3, 2]

# my_tupple = (1, 2, 3, 4, 5,"Rahul", "Masurkar","Python", "Programming", "Language")
# print(my_tupple()) #(1, 2, 3, 4, 5, 'Rahul', 'Masurkar', 'Python', 'Programming', 'Language')
# print(type(my_tupple)) #<class 'tuple'>

# my_tupple[2]="sunil"
# print(my_tupple) #TypeError: 'tuple' object does not support item assignment

#Q1 what will be the output of the following code snippet?

# init_tuple = ()
# print(init_tuple.__len__())

# #Q2 what will be the output of the following code snippet?
# init_tuple1 = 'a','b'
# init_tuple2 = ('a','b')
# print(init_tuple1 == init_tuple2) #True

# print(id(init_tuple1)) #140432878792448
# print(id(init_tuple2)) #140432878792448

# init_tuple1 = 1,2
# init_tuple2 = (3,4)
# print(init_tuple1+init_tuple2) #(1, 2, 3, 4)


# init_tuple = ('Python',)*3
# print(init_tuple) #


# init_tuple = (1,)*3
# init_tuple[0] = 2 #TypeError: 'tuple' object does not support item assignment
# print(init_tuple) 


# init_tuple = ((1,2),)*7
# print(len(init_tuple[3:8])) #4
# print(init_tuple[3:8]) #((1, 2), (1, 2), (1, 2), (1, 2))

 
# a = [4,0,2,1,3]
# b = [4,3,5,1,0,0]
# a.sort()
# b.sort()
# a.reverse()
# b.reverse()
# print(a) #[4, 3, 2, 1, 0]
# print(b) #[5, 4, 3, 1, 0, 0]

#remove the zero from the list and add it at the end of the list
# a = [4,0,2,1,3]
# b = [4,3,5,1,0,0]
# for i in a:
#     if i == 0:
#         a.remove(i)
#         a.append(i)
# print(a) #[4, 2, 1, 3, 0]

# for j in b:
#     if j == 0:
#         a.remove(j)
#         a.append(j)
# print(b) #[4, 2, 1, 3, 0]


# A = [1,2,2,3,4,4,5]
# new=[]

# for i in A:
#     if i not in new:
#         new.append(i)
#     else:
#         continue
# print(new) #[1, 2, 2, 3, 4, 4, 5]


# A = [1,2,3],[2,3,4],[3,4,5]
# for i in A[0]:
#     if i in A[1] and i in A[2]:
#         print(i) #3


# arr = [10, 11, 7, 12, 14]
# n = len(arr)
# val = 0
# for i in range(n-1):
#     diff = abs(arr[i] - arr[i+1])
#     val += diff
# print(val)
        

# for i in range (1,5):
#     if i == 3:
#         continue
#     print(i) #1 2 4
    

# a = [1, 2,3, 4, 5]
# for i,j in zip(range(1,6), range(5,0,-1)):
#     if i == 3 and j == 3:
#         continue    
    
#     print(i,"   ",j) #1     5
    
# #wap to move 
# a = "prashant*is*a*good*programmer"
# new = ""
# for i in a:
#         if i == "*":
#             new += i
#             a = a.replace(i,"")
            

# print(a)
# print(str(new+a))
    

# #bodmas rule

# a= 50
# b=30
# c=20
# d=10
# print((a+b)*c/d) #160
# print((a-b)*(c/d)) #40
# print(a+(b*c)/d) #110


# x=['A','B','C']
# y= ['A','B','C']
# z=[1,2,3,4]
# print(x==y) #True
# print(x==z) 
# print(x!= z)


# #write a program to check if the given string are anagrams of each other
# a= "listen"
# b= "silent"


# if sorted(a) == sorted(b):
#     print("The strings are anagrams.")
# else:
#     print("The strings are not anagrams.")


# str1 = "This is my sentence" 
# count =1
# for i in str1:
#     if i == " ":
#         count += 1
# print(count) #5


A = [1, 2, 3, 4]

    
    
    







