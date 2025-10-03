'''file_name=input("enter a file:")
file_handler=open(file_name,"a")
if file_handler.writable():
    name=input("enter a name:")
    age=int(input("enter a age:"))
    place=input("enter a place:")
    if(age>=18):
        file_handler.write(f"name:{name}\n")
        file_handler.write(f"age:{age}\n")
        file_handler.write(f"place:{place}\n")
        print("you are eligible")
        file_handler.write("you are eligible")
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
else:
    print("not ok")
file_handler.close()'''

file_name=input("enter a file:")
ggg=[]
with open(file_name,"a")as file:
    name=input(f"enter a name:")
    age=input(f"enter a age:")
    place=input(f"enter a place:")
    ggg.append({"name":name,"age":age,"place":place})
    file.write(f"name:{name}\n")
    file.write(f"age:{age}\n")
    file.write(f"place:{place}\n")
    file.write("\n")
    print("recods:",ggg)
        
        
        
    

