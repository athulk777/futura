# a=int(input("enter the number"))
#
# if a%2==0:
#     print(" even ")
# else:
#     print("odd ")
# a=1
# b=2
# c=3
# if a>b and a>c:
#     print('a is greater')
# elif b>a and b>c:
#     print('b is graeter')
# else:
#     print('c is greater')
# a=int(input('enter the marks'))
# if a>100:
#     print('invalid')
# elif if a>90 and a<=100:
#     print('a gdrade'
# elif a>80 and a<=90:
#     print('b grade')
# elif a>70 and a<=80:
#     print('c grade')
# else:
#     print('failed')
# name="navin"
# for i in name:
#     print(i)
# for i in range(5,16):
#     if i%2==0:
#         print(i)
# for i in range(5,16):
#     if i%2!=0:
#         print(i)
# a=int(input("enter the number"))
# for i in range(1,11):
#     print(i*a)
# a=int(input("enter the number"))
# for i in range(1,11):
#     b=i*print(i,"*",a,"=",b)
# i=1
# while i<=10:
#     print(i)
#     i+=1
# i=10
# while i>=1:
#     print(i)
#     i-=1
# for i in range (1,21):
#     if i%2==0:
#         continue
#     if i>7:
#          break
#     print(i)
# name="ben"
# print(name[0])
# print(name[1])
# print(name[2])
# name="futura calicut"
# newstr=name[0:15]
# print(newstr)
# txt = "futura calicut"
# print(txt.lower())
#
# txt = "futura calicut"
# print(txt.upper())
#
# txt = "futura calicut"
# print(txt.replace("calicut", "kochi"))
#
# txt = "futura calicut"
# print(txt.split())
#
# txt = "futura calicut"
# print(txt.count("a"))
#
# txt = "futura calicut"
# print(txt.startswith("f"))
#
# txt = "futura calicut"
# print(txt.endswith("t"))
#
# txt = "futura calicut"
# print(txt.capitalize())
#
# txt = "futura calicut"
# print(txt.islower())
#
# txt = "FUTURA CALICUT"
# print(txt.isupper())
#
# txt = "futura calicut"
# print(txt.find("calicut"))
# a=int(input("enter the number"))
# if a==0:
#     print("zero")
# elif a<0:
#      print("negative")
# elif a>0:
#    print("positive")
# a= ["apple","banana","cherry"]
# b=[1,2]
# a.extend(b)
# print(a)
# thislist = ["apple","banana","cherry"]
# thislist.clear()
# print(thislist)
# a=["1","2","3","4","5","6","7","8","9"]
# a.append("apple")
# a.pop(2)
# print(a)



# list1 = [1, 2, 2, 3, 4, 4, 5]
# unique_list = list(set(list1))
# print("List after removing duplicates:", unique_list)


# class Student:
#       def method1(self):
#           print("method1")
#       def method2(self):
#           print("method2")
# obj=Student()
# obj.method1()
#
# obj1=Student()
# obj1.method1()
#
# obj2=Student()
# obj2.method2()

# class Student:
#     def __init__(self):
#         print("constructor")
#
#     def method2(self):
#         print("method2")
#
# obj = Student()
# obj1 = Student()

 # class College:
 #    def __init__(self):
 #         print("constructor")
 #
 #     def method2(self):
 #         print("method2")
#
# obj = College()
#

# class Student:
#     def __init__(self,name,mark):
#            self.name=name
#            print(self.name)
#            self.mark=mark
#            print(self.mark)
#
#     def method(self):
#         print("method1")
#
#     def method(self):
#         print("method2")
#
# obj=Student("puyol",100)
# obj1=Student("carlos",100)
#


# class bankaccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#         print(self.balance)
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("insufient balance")
#         else:
#             self.balance -= amount
#             print(self.balance)
#
#
# obj=bankaccount("aswin", 1000)
# obj.deposit(500)
# obj.withdraw(2500)
#

# class vehicle:
#     def start(self):
#         print("vehicle start")
#
# class car(vehicle):
#     def drive(self):
#         print("car drive")
#     def drive(self):
#         print("car drive")
#
# obj=car()
# obj.start()
# obj.drive()
#

# class parent:
#     def student_name(self):
#         print("student name")
#
# class student(parent):
#     def student_mark1(self):
#         self.mark1= int(input("enter your mark of subject1"))
#         self.mark2= int(input("enter your mark of subject2"))
#     def calculate(self):
#         self.total= self.mark1+self.mark2
#         # print(self.total)
#         self.average=self.total/2
#         # print(self.average)
#
#     def display(self):
#          # print(self.mark1)
#          print(self.total)
#          print(self.average)
#
# obj= student()
# obj.student_name()
# obj.student_mark1()
# obj.calculate()
# obj.display()

# class person:
#     def input_name(self):
#         self.name = input("Enter employee name: ")
# class Employee:
#     def input_salary(self):
#         self.age = input("Enter employee name: ")
#     def input_salary(self):
#         self.basicsalary =int(input("Enter employee salary: "))
#         self.bonus = int(input("Enter employee bonus: "))
#     def calculate(self):
#         self.total=self.basicsalary+self.bonus
#     def display(self):
#         print("employee:", self.name)
#         print("total salary:",self.total)
#
# obj=Employee()
# obj.input_name()
# obj.input_salary()
# obj.calculate()
# obj.display()
#

#
# # class parrot:
# #     def fly(self):
# #         print("parrot can fly")
# #     def swim(self):
# #         print("parrot cant swim")
# #
# # class penguin:
# #     def fly(self):
# #         print("penguin can fly")
# #     def swim(self):
# #         print("penguin can swim")
# #
# # def test(bird):
# #         bird.fly()
# #         bird.swim()
#
# obj=parrot()
# test(obj)
# obj1=penguin()
# test(obj1)


# class college:
#     def department(self,dpt_name):
#         print("parent method",dpt_name)
#
# class student(college):
#     def department(self,dpt_name):
#         super().department("ds")
#         print("child method",dpt_name)
#
# obj=student()
# obj.department("css")


# sum=0
# for i in range(100,201):
#     sum+=i
# print(sum)
#

# list1=[1,2,3,4,5]
# even=[i for i in list1 if i%2==0]
# print(even)

# list1=[10,-2,5,-7,8,-1]
# positive=[i for i in list1 if i>0]
# print(positive)
#
#
#

  number=[4,5,6,7,8,9]
  a=[i for i in number if i%2==0]
  print(a)

# i in world]
# print(a)world=["hello world"]
# a=[i for

