from tkinter import *
from PIL import Image, ImageTk
import databaseconnect
from tkinter import ttk
import sqlite3
from tkinter import messagebox as msg
import subprocess

userRole=[
    "admin",
    "user",
    "other"
]


master = Tk()
master.geometry("500x400+300+0")
master.title("Sign-Up Page")
master.config(bg= "white")
master.resizable(0,0)
image= Image.open("./bg.jpg")
photo=ImageTk.PhotoImage(image)

def signup():
    subprocess.Popen(["python", "signin.py"])

def sign():
    fullname=ent2.get()
    username=ent3.get()
    userrole=entuser.get()
    password= ent4.get()
    remark=txt1.get("1.0", "end")

    if username=="" or password=="" or remark=="":
        msg.showinfo("Alert", "Empty record is not allowed, please fill the form")
    else:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(' ' 'INSERT INTO users(fullname, username, userrole, password,remark) VALUES(?,?,?,?,?)' ' ',(fullname, username, userrole, password, remark))
        con.commit()
        msg.showinfo("Alert", "Successfully registered")
        master.destroy()
        signup()




imglb= Label(master, image=photo)
imglb.place(relheight=1, relwidth=1)
lbl1= Label(master, text="Signup Page", font=("verdana", 10, "bold"), foreground="#000000", background="white", underline=5)
lbl1.grid(row=0, column=1)


lbl2=Label(master, text="Full Name: ", font=("verdana", 10, "bold"), foreground="#000000", background="white", underline=5)
lbl2.grid(row=1, column=0)

ent2= Entry(master,width=50, relief=FLAT)
ent2.grid(row=1, column=1)

lbl3= Label(master, text="Username:", font=("verdana",10,"bold"), foreground="#000000", background="white", underline=5)
lbl3.grid(row=2, column=0)
ent3= Entry(master, width=50, relief=FLAT)
ent3.grid(row=2, column=1)

lbluser=Label(master, text="User Role: ", font=("verdana", 10, "bold"), foreground="#000000", background="white", underline=5)
lbluser.grid(row=3, column=0)
entuser=ttk.Combobox(width=40, value=userRole)
entuser.grid(row=3, column=1)

lbl4= Label(master, text="Password: ",font=("verdana", 10, "bold"), foreground="#000000", background="white", underline=5)
lbl4.grid(row=4, column=0)
ent4= Entry(master, width=50, relief=FLAT, show="*")
ent4.grid(row=4, column=1)

lbl5= Label(master, text="REMARK:",font=( "verdana", 10, "bold"), foreground="#000000", background="white", underline=5)
lbl5.grid(row=5, column=0)
txt1= Text(master, width=40, height=10)
txt1.grid(row=5, column=1,pady=10)

btn=Button(master, text="Sign Up", foreground="white", background="black", width=20, command=sign)
btn.grid(row=6, column=1)

master.mainloop()