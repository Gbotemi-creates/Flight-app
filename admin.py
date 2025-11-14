import tkinter as tk
from PIL import Image, ImageTk
import tkinter.messagebox as message
import sqlite3
import databaseconnect
from tkinter import ttk
from tkinter import END, ttk
master=tk.Tk()
master.geometry("1000x1000+300+0")
master.title("Admin Dashboard")
master.resizable(0,0)
master.configure(background= "#141444")
import subprocess

def frontdesk():
    subprocess.Popen(["python3", "office.py"])

def fetch_data():
    con=sqlite3.connect('airline.db')
    cur=con.cursor()
    cur.execute(''' select * from flights ''')
    rows= cur.fetchall()
    con.close()
    return rows

def fetch_passengers():
    con=sqlite3.connect('airline.db')
    cur=con.cursor()
    cur.execute(''' select * from passengers ''')
    rows_passenger= cur.fetchall()
    con.close()
    return rows_passenger

def display_data():
    for row in fetch_data():
        tree.insert("", END, value=row)

def display_data_passenger():
    for row_passenger in fetch_passengers():
        tree_passenger.insert("", END, value=row_passenger)

def add():
    flight_number= e1.get()
    origin=e2.get()
    departure_time=e3.get()
    arrival_time=e4.get()
    destination=e5.get()
    if flight_number=="" or origin=="" or departure_time=="" or arrival_time=="" or destination=="" :
        message.showinfo("prompt", "EMpty record is not allowedd, please fill the form")
    elif flight_number and origin and departure_time and arrival_time and destination:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(''' insert into flights(flight_number, origin, departure_time, arrival_time, destination)
                                        values(?, ?, ?, ?, ?)''',(flight_number, origin, departure_time, arrival_time, destination))
        message.showinfo("Alert", "records sent successfully to flights table")
        con.commit()
        con.close()
        e1.delete(0, tk.END)
        e2.delete(0, tk.END)
        e3.delete(0, tk.END)
        e4.delete(0, tk.END)
        e5.delete(0, tk.END)


def search():
    flight_number=e1.get()
    if flight_number:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(''' select flight_number, origin, departure_time, arrival_time, destination from flights where flight_number=?
                    ''',(flight_number,))
        result=cur.fetchone()
        con.close()
        if result:
            e2.insert(0, result[1])
            e3.insert(0, result[2])
            e4.insert(0, result[3])
            e5.insert(0, result[4])

        else:
            message.showinfo("Prompt", "Record does not exist in flight table")
            e1.delete(0,tk,END)
            e2.delete(0,tk,END)
            e3.delete(0,tk,END)
            e4.delete(0,tk,END)
            e5.delete(0,tk,END)

def update():
    flight_number=e1.get()
    origin=e2.get()
    departure_time=e3.get()
    arrival_time=e4.get()
    destination=e5.get()

    if flight_number and origin and arrival_time and departure_time and destination:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(''' update flights
                    set origin=?, arrival_time=?, departure_time=?, destination=?
                    where flight_number=? ''', (origin, departure_time, arrival_time, destination, flight_number))
        con.commit()
        con.close()
        if cur.rowcount>0:
            message.showinfo("Alert", "Record updated successfully")
        else:
            message.showinfo("Prompt", "Record is not found")
    else:
        message.showinfo("Prompt", "Please Enter a Flight Number")

def delete():
    flight_number=e1.get()
    if flight_number:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(''' delete from flights where flight_number=? ''',(flight_number,))
        con.commit()
        con.close()
        if cur.rowcount>0:
            message.showinfo("prompt", "Record deleted successfully")
        else:
            message.showinfo("prompt", "Flight number is not in flights table")
    else:
        message.showinfo("prompt", "Enter a flight number to delete flight")

def findUser():
    user_id=entid.get()

    if user_id:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(''' select id, userName, userRole from users where id=?
                    ''', (user_id))
        result=cur.fetchone()
        con.close()
        if result:
            entfullname.insert(0, result[1])
            user_role.insert(0, result[2])
        
        else:
            message.showinfo("prompt", "Record does not exist in flights table")
            entid.delete(0,tk, END)
            entfullname.delete(0,tk,END)
            user_role.delete(0,tk,END)


def deleteUser():
    user_id=entid.get()
    if user_id:
        con=sqlite3.connect('airline.db')
        cur=con.cursor()
        cur.execute(''' delete from users where id=? ''', (user_id))
        con.commit()
        con.close()
        if cur.rowcount>0:
            message.showinfo("prompt", "Record deleted successfully")
        else:
            message.showinfo("prompt", "User ID is not in users table")
    else:
        message.showinfo("Prompt", "Enter a User ID to delete user")
    entid.delete(0,tk,END)
    entfullname.delete(0,tk.END)
    user_role.delete(0,tk.END)

lbl1= tk.Label(master, text="Flight Dashboard", font=("verdana", 50, "bold"), fg="#fff", bg="#141444", underline=5)
lbl1.place(x=250, y=0)

leftFrame= tk.Frame(master, width=500,height=1000)
l1=tk.Label(leftFrame, text="Flight Number", fg="#000", font=("verdana", 12, "bold"))
l1.place(x=0, y=30)

e1=tk.Entry(leftFrame, width=50, border=5)
e1.place(x=150, y=30)

l2=tk.Label(leftFrame, text="Origin", fg="#000", font=("verdana", 12, "bold"))
l2.place(x=0, y=60)

e2=tk.Entry(leftFrame, width=50, border=5)
e2.place(x=150, y=60)

l3=tk.Label(leftFrame, text="Departure_time", fg="#000", font=("verdana", 12, "bold"))
l3.place(x=0, y=90)

e3=tk.Entry(leftFrame, width=50, border=5)
e3.place(x=150, y=90)

l4=tk.Label(leftFrame, text="Arrival_time", fg="#000", font=("verdana", 12, "bold"))
l4.place(x=0, y=120)

e4=tk.Entry(leftFrame, width=50, border=5)
e4.place(x=150, y=120)

l5=tk.Label(leftFrame, text="Destination", fg="#000", font=("verdana", 12, "bold"))
l5.place(x=0, y=150)

e5=tk.Entry(leftFrame, width=50, border=5)
e5.place(x=150, y=150)

leftFrame.place(x=0,y=150)
btnAdd= tk.Button(leftFrame, text="Add Flight", fg="#000", bg="#fff", command=add)
btnAdd.place(x=150, y=180)

btnSearch= tk.Button(leftFrame, text="Search Flight", fg="#000", bg="#fff", command=search)
btnSearch.place(x=230, y=180)

btnUpdate= tk.Button(leftFrame, text="Update Flight", fg="#000", bg="#fff", command=update)
btnUpdate.place(x=320, y=180)

btnDelete= tk.Button(leftFrame, text="Delete Flight", fg="#000", bg="#fff", command=delete)
btnDelete.place(x=420, y=180)

lblfront= tk.Button(master, text="Go to Front Desk", font=("verdana", 30, "bold"), bg="white", fg="#3B3B3F", underline=0, command=frontdesk)
lblfront.place(x=600, y=80)

lblid= tk.Label(master, text="ID", font=("verdana", 10), bg="#141444", fg="white")
lblid.place(x=0,y=400)
entid=tk.Entry(master,width=50)
entid.place(x=100, y=400)

lblfullname= tk.Label(master, text="User Name", font=("verdana", 10), bg="#141444", fg="white")
lblfullname.place(x=0, y=450)
entfullname= tk.Entry(master, width=50)
entfullname.place(x=100,y=450)

lbluser_role= tk.Label(master, text="User Role", font=("verdana", 10), bg="#141444", fg="white")
lbluser_role.place(x=0, y=500)
user_role=["Admin", "User"]
user_role=ttk.Combobox(master,width=47, value=user_role)
user_role.place(x=100,y=500)

btnFind=tk.Button(master, text="Find User", fg="#000", bg="white", command=findUser)
btnFind.place(x=100,y=550)

btnDelete=tk.Button(master, text="Delete User", fg="#f00", bg="white", command=deleteUser)
btnDelete.place(x=200, y=550)

rightframe=tk.Frame(master, width=500, height=1000, bg="#80184c")
lbr=tk.Label(rightframe, text="Flight Booking")
lbr.place(x=0, y=0)

cols=["ID", "Flight Number", "Origin","Departure TIme", "Arrival TIme", "Destination"]
colsp=["ID", "Name", "Age", "Gender","Passport Number", "Contact"]
tree= ttk.Treeview(rightframe, columns=cols, show="headings")
for col in cols:
    tree.heading(col,tex=col)
    tree.column(col,width=80)
tree.place(x=0,y=50)

lbrp=tk.Label(rightframe, text="Passengers Manifest")
tree_passenger= ttk.Treeview(rightframe, columns=colsp, show="headings")
lbrp.place(x=0,y=300)
for colp in colsp:
    tree_passenger.heading(colp,text=colp)
    tree_passenger.column(colp, width=80)
tree_passenger.place(x=0,y=350)
rightframe.place(x=500, y=150)
display_data()
display_data_passenger()




master.mainloop()