# print('prashntjha777'.isalnum()) #True
# print('prashntjha'.isalpha()) #True
# print('777f'.isdigit())
# print('sdsdsdsd'.isllower())
# print(''.islower())
# print('PRASHNTJ'.isupper())
# print('My Name Is Prashant'.istitle())
# print(''.istitle())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))

# print("siya".find("a"))
# print("siya".index("a"))
# print("siya dalvi".count("a"))


#check if a key exist in a dictionary
# mydict = {"name": "Alice" , "age": 30}
# if "age" in mydict:
#     print("Key Exists")

#count frequency of elememnt in a list using a dictionary

# list1 = [1,2,3,4,5]

# freq = {}

# for i in list1:
#     key = str(i)   # number la string madhe convert karto
#     freq[key] = freq.get(key, 0) + 1
# print(freq)



######### exception handling ############
# n1=int(input("enter first value:"))
# n2=int(input("enter second value:"))
# try:
#     print(n1/n2)
# except:
#     print("can't divide by zero")
# print("to be continue")

# try:
#    n1=int(input("enter first value:"))
#    n2=int(input("enter second value:"))
#    print(n1/n2)
# except ZeroDivisionError:
#     print("can't divide by zero")
# except ValueError:
#     print("enter only integer value")
# print("to be continue")


# try:
#     a=int(input("enter first integer no:"))
#     b=int(input("enter second integer no:"))
#     print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#     print(message)    


# try:
#     a=int(input("enter first integer value:"))
#     b=int(input("enter second integer value:"))
#     print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#     print("enter correct number:",message)
# except:
#     print("this is default part of except block")        


# try:
#      a=int(input("enter first integer value:"))
#      b=int(input("enter second integer value:"))
#      print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#      print("enter correct number:",message)
# else:
#      print("everything is ok")        



# try:
#     a=int(input("enter first integer value:"))
#     b=int(input("enter second integer value:"))
#     print(a/b)
# except(ValueError,ZeroDivisionError)as message:
#     print("enter correct number:",message)
# finally:
#     print(" i will always execute")        


# try:
#     a=int(input("enter first number"))
#     b=int(input("enter second number"))
#     try:
#         print(a/b)
#     except ZeroDivisionError as msg:
#         print(msg)
# except ValueError as msg:
#     print(msg)            
        
# try:
#     a=int(input("enter first number:"))
#     b=int(input("enter second nnumber:"))
#     print(a/b)
# except(ZeroDivisionError,ValueError)as message:
#     print(message)
# else:
#     print("there are no error in try block") 
# finally:
#     print("i am finally block i always executed  ")           
      

# mylist=[5,7,8,3,7,8,9,2,3]
# newlist=[]
# for i in range(len(mylist)):
#     count=0
#     key=mylist[i]
#     j=i+1
#     while j<len(mylist):
#         if key==mylist[j]:
#             newlist.append(key)
#         j=j+1
# print(len(newlist))           



# list=[7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])


# i=1
# while i<=5:
#     print(i)
#     i=i+1


# username=""
# password=""
# while username!="admin" or password!="admin":
#     username=input("enter username:")
#     password=input("enter password:")


# name="programming"
# vowels=['a','e','i','o','u']
# cons=0
# vowel=0
# for i in name:
#     if i in vowels:
#         vowel +=1   
#     else:
#         cons +=1
# print("consonent=",cons)
# print("vowels=",vowel)        

#remove all occurrences of an element in a list
# a = [1, 2, 2, 3, 4, 2]
# e = 2
# while e in a:
#     a.remove(e)
# print(a)

#calculate the product of list element
# def product_of_list(lst):
#     result = 1
#     for num in lst:
#         result *= num
#     return result
# numbers = [2, 3, 4, 5]
# print(product_of_list(numbers))


########file handling in python##########

# f=open("myfile.txt","w")
# print("name of file:",f.name)
# print("file mode:",f.mode)
# print("readeble:",f.readable())
# print("writeable:",f.writable())
# print("file closesd:",f.closed)
# f.close()
# print("file closed:",f.closed)



# f=open("myfile.txt","a")
# f.write("\n pune is a smart city")
# f.close()
# print("file operation is done")


# f=open("myfile.txt","w")
# mylist=["prashant","mahesh","suresh"]
# f.writelines(mylist)
# f.close()
# print("written work has done successful")

# f=open("myfile.txt","r")
# print(f.read())
# f.close()


# with open("myfile.txt","w") as f:
#     f.write("amit\n")
#     f.write("ashish\n")
#     f.write("prashant\n")
#     print("file closed:",f.closed)
# print("file closed:",f.closed)  


# with open("myfile.txt","r") as f:
#     content=f.read()
#     print(content)

# import csv
# f=open("student.csv","a",newline="")
# a=csv.writer(f)
# a.writerow(["studentid","rollno","name","mobileno"])


# studentid=int(input("enter student id:"))
# rollno=int(input("enter roll no:"))
# name=input("enter your name")
# mobileno=int(input("enter your mobile no"))
# a.writerow([studentid,rollno,name,mobileno])
# print("student record has save")

# import csv

# f = open("gauri.csv", "a", newline="")
# a = csv.writer(f)

# a.writerow(["rollno","name","mobileno","p1","p2","p3","total","percentage","email","result"])

# rollno = int(input("enter rollno:"))
# name = input("enter name:")   
# mobileno = input("enter your mobileno:")
# email = input("enter your email:")

# p1 = int(input("enter p1:"))
# p2 = int(input("enter p2:"))
# p3 = int(input("enter p3:"))

# total = p1 + p2 + p3
# percentage = (total / 300) * 100   

# if p1 < 40 or p2 < 40 or p3 < 40:
#     result = "Fail"
# else:
#     result = "Pass"


# a.writerow([rollno, name, mobileno, p1, p2, p3, total, percentage, email, result])

# print("student record has saved")

# f.close()