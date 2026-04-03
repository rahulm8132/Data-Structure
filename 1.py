name = "rahul masurkar"
#indexing
print(name[0]) #r     
print(name[1]) #a
print(name[2]) #h
print(name[3]) #u
print(name[4]) #l   
print(name[5]) #space
print(name[6]) #m   
print(name[7]) #a
print(name[8]) #s
print(name[9]) #u
print(name[10]) #r
print(name[11]) #k
print(name[12]) #a
print(name[13]) #r


print(name[-1]) #r
print(name[0:5])#rahul
print(name[1:])#ahul masurkar
print(name[:5]) #rahul
print(name[:]) #rahul masurkar
print(name[0:10:2]) #rhlms

print(name[::-1]) #rakrusam luhaR

#print(name[15]) #error


s = "python is a high level programming language"
print(s.lower()) #python is a high level programming language
print(s.upper()) #PYTHON IS A HIGH LEVEL PROGRAMMING LANGUAGE
print(s.swapcase()) #PYTHON IS A HIGH LEVEL PROGRAMMING LANGUAGE
print(s.title()) #Python Is A High Level Programming Language
print(s.capitalize()) #Python is a high level programming language




print("Subject Marks")
phy= 50
chem= 60
maths= 70
print("Physics: {} chemistry: {} maths: {}".format(phy,chem,maths)) #Physics: 50 chemistry: 60 maths: 70
print("Physics: {0} chemistry: {1} maths: {2}".format(phy,chem,maths)) #Physics: 50 chemistry: 60 maths: 70
print("Physics: {x} chemistry: {y} maths: {z}".format(x=phy, y=chem, z=maths)) #Physics: 50 chemistry: 60 maths: 70
total = phy + chem + maths
print("Roll No","7".zfill(4)) #Roll No 0007
print("Total marks: ",f"{total}")


for i in range(1, 5): #i=2
    print(i) #1 2 3 4
    
for i in range(1, 11):
  print(i*2 , "" , i*3," ", i*4," " ,i*5,"" )#i=3
  print()
for i in range(1, 11):
 print(i*11 , "" , i*12," ", i*13," " ,i*14,"" ) #i =4    f