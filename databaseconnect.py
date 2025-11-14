import sqlite3
con=sqlite3.connect('airline.db')
cur=con.cursor()
cur.execute(''' create table if not exists users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullName VARCHAR(20) ,
            userName VARCHAR(20) ,
            userRole VARCHAR(20) ,
            password VARCHAR(20) ,
            remark VARCHAR(50) 
            )
            ''')

cur.execute(''' create table if not exists flights(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            flight_number VARCHAR(20) UniQUE NOT NULL,
            origin VARCHAR(20) UniQUE NOT NULL,
            departure_time VARCHAR(20) UniQUE NOT NULL,
            arrival_time VARCHAR(20) UniQUE NOT NULL,
            destination VARCHAR(50) UniQUE NOT NULL
            )
            ''')

cur.execute(''' create table if not exists passengers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(20) NOT NULL,
            age INTEGER NOT NULL,
            gender VARCHAR(10) NOT NULL,
            passport_number VARCHAR(20) NOT NULL,
            contact VARCHAR(15) NOT NULL
            )
            ''')