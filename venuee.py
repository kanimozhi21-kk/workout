'''open("ve2.txt","x")
f=open("ve2.txt","w")
f.write("name:hall a,num:100,cost:5000\n")
f.write("name:hall  b,num:200,cost:15000\n")
f.write("name:hall  c,num:250,cost:10000\n")
f.close()'''
'''def readVenueList():
    venueList=[]
    with open("ve2.txt","r")as g:
        for line in g:
            parts=line.strip().split(":")
            if len(parts)==3:
                dic={"name":parts[0].split("|")[1],
                     "num":parts[1].split("|")[1],
                     "cost":parts[2].split("|")[1]}
                venueList.append(dic)
                
            else:
                print(f"line format incorrect:{line.strip()}")
    #return(venueList)
venues=readVenueList()'''

from tkinter import*

win=Tk()
win.geometry("500x500")
win.title("scroll")

myframe=Frame(win)
myframe.pack()

yscrollbar=Scrollbar(myframe,orient=VERTICAL)
xscrollbar=Scrollbar(myframe,orient=HORIZONTAL)
txtBox=Text(myframe,height=200,width=50,yscrollcommand=yscrollbar.set,xscrollcommand=xscrollbar.set,wrap="none")

for i in range(400):
    txtBox.insert(END,"\npython is very wonderfull languvage")

yscrollbar.config(command=txtBox.yview)
xscrollbar.config(command=txtBox.xview)
yscrollbar.pack(side=RIGHT,fill=Y)
xscrollbar.pack(side=BOTTOM,fill=X)

txtBox.pack()
win.mainloop()

