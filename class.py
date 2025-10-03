'''class newclass:
    n=7
    def __init__(self,name):
        self.name=name
        print("new")
    def printl(self):
        print(self.name)

obj=newclass("kani")
print(obj.n)
obj.printl()
obj1=newclass("swathi")
print(obj1.n)
obj1.printl()
obj1.n=23
print(obj,obj1.n)

class myclass():
    x=5
print(myclass)
obj=myclass()
print(obj.x)
'''

'''class myclass():
    x=5
    def new1(self):
        print(self)
        print("element")
ob=myclass()
print(ob)
ob.new1()
ob1=myclass()
print(ob1)
ob1.new1()'''
from tkinter import*
def switch_page(current_page,page_type):
    current_page.destory()
    new_page=Tk()
    new_page.title(f"{page_type}page")
    new_page.geometry("800x600")
    new.pageconfigure(bg="lightblue")
    Label(new_page,text=f"the{page_type}page").pady=(50)
    Button(new_page,text="back",command=lambda:switch_page(new_page,"main")).pack(pady=20)
    def main_page():
        main=tk()
        Label(main,text="welcome").pack(pady=50)
        label=Button(main,text="HOME",command=main_page,bg="black",fg="white",height=1).place(relx=0.02,rely=0.00)
        menu_but=Button(main,text="MENU",command=menu,bg="black",fg="white",height=1).place(relx=0.06,rely=0.00)
        about_but=Button(main,text="ABOUT",command=about,bg="black",fg="white",height=1).place(relx=0.1,rely=0.00)
        con_but=Button(main,text="CONTACT",command=about,bg="black",fg="white",height=1).place(relx=0.14,rely=0.00)
        
    
