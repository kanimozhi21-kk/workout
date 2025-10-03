from tkinter import *
from tkinter import font
#from PIL import Image
from tkinter import PhotoImage

bus=Tk()
bus.geometry("700x700")
bus.configure(bg="light cyan")

#font=Frame(bus,height=100,width=100).place(relx=0.50,rely=0.23)
img1=PhotoImage(file="photo1.jpg")
label1=Label(bus,image=img1,width=200,height=200)
label1.place(relx=0.52,rely=0.52)

img=PhotoImage(Image.open("busim.jpg"))
label=Label(bus,image=img)
label.pack()



label_name1=Label(bus,text="NAME:")
label_name1.pack()
entry_name1=Entry(bus)
entry_name1.pack()

label_dob1=Label(bus,text="DOB:")
label_dob1.pack()
entry_dob1=Entry(bus)
entry_dob1.pack()

label_place1=Label(bus,text="PLACE:")
label_place1.pack()
entry_place1=Entry(bus)
entry_place1.pack()

label_no=Label(bus,text="PHONE_NO:")
label_no.pack()
entry_no=Entry(bus)
entry_no.pack()




bus.mainloop()
