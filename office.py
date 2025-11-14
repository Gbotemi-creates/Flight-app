import tkinter as tk
from PIL import Image,ImageTk
import tkinter.messagebox as msg
import sqlite3
import databaseconnect
import random
def save_passenger():
    name=ent1.get()
    age=ent2.get()
    gender=ent3.get()
    passport_number=ent4.get()
    contact=ent5.get()
    if name=="" or age=="" or gender=="" or passport_number=="" or contact=="":
        msg.showinfo("alert","All fields are required")
        return
    con=sqlite3.connect('airline.db')
    cur=con.cursor()
    cur.execute(''' SELECT COUNT(*) from passengers where passport_number=?''',(passport_number,))
    exits=cur.fetchone()[0]
    if exits:
        msg.showerror("Error","Passenger with this passport number already exists")
    else:
        cur.execute(''' insert into passengers(name,age,gender,passport_number,contact)
                    VALUES(?,?,?,?,?)''',(name,age,gender,passport_number,contact))
        con.commit()
        msg.showinfo("success","Passenger detaiols saved successfully")
    ent1.delete(0,'end')
    ent2.delete(0,'end')
    ent3.delete(0,'end')
    ent4.delete(0,'end')
    ent5.delete(0,'end')

def generate_seat_number():
    seat_number=f"{random.randint(100,9999)}"
    seat_row=random.choice(["ADB","BCF","CDG","DRTS","ERTE","FGSD"])
    return seat_number + seat_row

# print(generate_seat_number())

def submit_booking(): 
    try: 
        flight_id=ent6.get()
        passenger_id=ent7.get() 
        book_flight(flight_id,passenger_id)
    except ValueError:
        msg.showerror("Error","Invalid input. please enter valid integer for id")

def book_flight(passenger_id,flight_id):
    passenger_id=ent6.get()
    flight_id=ent7.get()
    if passenger_id=="" or flight_id=="":
        msg.showinfo("alert","All fields are required")
        return
    con=sqlite3.connect('airline.db')
    cur=con.cursor()
    cur.execute(''' SELECT COUNT(*) from passengers where id=?''',(passenger_id,))
    passenger_exists=cur.fetchone()[0]
    if not passenger_exists:
        msg.showerror("Error","Passenger with this ID does not exist")
        return
    cur.execute(''' SELECT COUNT(*) from flights where id=?''',(flight_id,))
    flight_exists=cur.fetchone()[0]
    if not flight_exists:
        msg.showerror("Error","Flight with this ID does not exist")
        return
    seat_number=generate_seat_number()
    cur.execute(''' insert into bookings(passenger_id,flight_id,seat_number)
                VALUES(?,?,?)''',(passenger_id,flight_id,seat_number))
    con.commit()
    msg.showinfo("success","Flight booked successfully")
    ent6.delete(0,'end')
    ent7.delete(0,'end')

master=tk.Tk()
master.geometry("500x500+300+0")
master.title("User Dashboard")
master.configure(background="#ff40b6")
master.resizable(0,0)
# be able to fill passenger manifest
lbl1=tk.Label(master, text="Front Office Account", font=("verdana",30,"bold"), bg="#ff40b6", fg="black", underline=0)
lbl1.place(x=10,y=0)

lbl2=tk.Label(master,text="Name", font=("verdana",12), bg="#ff40b6", fg="black")
lbl2.place(x=50, y=80)

ent1=tk.Entry(width=50, relief="flat")
ent1.place(x=150,y=80)

lbl3=tk.Label(master,text="Age", font=("verdana",12), bg="#ff40b6", fg="black")
lbl3.place(x=50, y=110)

ent2=tk.Entry(width=50, relief="flat")
ent2.place(x=150,y=110)

lbl4=tk.Label(master,text="Gender", font=("verdana",12), bg="#ff40b6", fg="black")
lbl4.place(x=50, y=140)
# use combobox for gender
ent3=tk.Entry(width=50, relief="flat")
ent3.place(x=150,y=140)

lbl5=tk.Label(master,text="Passport Number", font=("verdana",12), bg="#ff40b6", fg="black")
lbl5.place(x=50, y=170)
ent4=tk.Entry(width=40, relief="flat")
ent4.place(x=200,y=170)

lbl6=tk.Label(master,text="contact", font=("verdana",12), bg="#ff40b6", fg="black")
lbl6.place(x=50, y=200)
ent5=tk.Entry(width=50, relief="flat")
ent5.place(x=150,y=200)

lbl7=tk.Label(master,text="Flight_Id", font=("verdana",12), bg="#ff40b6", fg="black")
lbl7.place(x=50, y=230)
ent6=tk.Entry(width=50, relief="flat")
ent6.place(x=150,y=230)

lbl8=tk.Label(master,text="Passenger_Id", font=("verdana",12), bg="#ff40b6", fg="black")
lbl8.place(x=50, y=260)
ent7=tk.Entry(width=40, relief="flat")
ent7.place(x=200,y=260)

btnsaveFlight=tk.Button(master, text="Save Flight", bg="#ffffb6", fg="black", command=save_passenger)
btnsaveFlight.place(x=250,y=290)

btnbookFlight=tk.Button(master, text="Book Flight", bg="#ffffb6", fg="black",command=submit_booking)
btnbookFlight.place(x=350,y=290)
master.mainloop()