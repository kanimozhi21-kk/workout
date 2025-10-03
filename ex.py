'''file_name=input("enter a file:")
#file_handler=open(file_name,"a")
#with open(file_name,'a')as file:
    #if file.write():
student_details=[]

name=input("enter a name:")
age=int(input("enter a age:"))
place=input("enter a place:")
student_details.append(name)
student_details.append(age)
student_details.append(place)
with open(file_name,'a')as file:
     for item in student_details:
         file.write(item)
print("you are eligible")
    file.write("you are eligible")
     m1=int(input("mark1"))
            m2=int(input("mark2"))
            m3=int(input("mark3"))
            m4=int(input("mark4"))
            m5=int(input("mark5"))
            m6=int(input("mark6"))
            total=m1+m2+m3+m4+m5+m6
        avg=total/6
        print("total:",total)
        print("average:",avg)
        file_handler.write(f"total:{total}\n")
        file_handler.write(f"avgerage:{avg}\n")
        file_handler.write(f"mark1:{m1}\n")
        file_handler.write(f"mark2:{m2}\n")
        file_handler.write(f"mark3:{m3}\n")
        file_handler.write(f"mark4:{m4}\n")
        file_handler.write(f"mark5:{m5}\n")
        file_handler.write(f"mark6:{m6}\n")
    else:
        print("not matched")
        file_handler.write("not matched\n")

file_handler.close()'''

file_name=input("enter a file:")
student_details=[]

name=input("enter a name:")
age=input("enter a age:")
place=input("enter a place:")
student_details.append(name)
student_details.append(age)
student_details.append(place)
with open(file_name,'a')as file:
     for item in student_details:
         file.write(item)
     
        
        
    
