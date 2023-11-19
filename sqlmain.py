import mysql.connector as m
from tkinter import messagebox
import datetime
con = m.connect(host='localhost', user='root', password='root')
cur = con.cursor()
cur.execute('create database if not exists lib')
cur.execute('use lib')
cur.execute('create table if not exists book(bcode int primary key,bname varchar(30),copies int,btype varchar(30))')
cur.execute('create table if not exists stu(stun varchar(30) primary key,password varchar(8))')
cur.execute('create table if not exists issbook(bcode int,bname varchar(30),studn varchar(30),btype varchar(30),issdate date,retdate date)')
cur.close()
def avabook():
    cur = con.cursor()
    cur.execute('select * from book where copies > 0;')
    a = cur.fetchall()
    cur.close()
    return a
def avabook_sear(a,b):
    if str(a) == '' or int(b) == '0' :
        cur = con.cursor()
        cur.execute('select * from book;')
        c = cur.fetchall()
        cur.close()
        return c
    else :
        cur = con.cursor()
        cur.execute('select * from book where bname = %s or bcode = %s;',(a,b))
        c = cur.fetchall()
        cur.close()
        return c
def res(a,b,e):
    #issdate=datetime.date.today()
    h=datetime.datetime.now()
    retdate = f'{h.year}-{h.month}-{h.day+5}'
    issdate=f'{h.year}-{h.month}-{h.day}'
    cur = con.cursor()
    c = cur.rowcount
    cur.execute('select count(*) from stu where stun = %s and password = %s group by stun', (b,e))
    f=cur.fetchall()
    if f[0][0]==1:
        cur.execute('select * from book where bcode = %s',(a,))
        d = cur.fetchall()
        cur.execute('update book set copies = copies - 1 where bcode = %s',(a,))
        messagebox.showinfo('', '    RESERVED RETURN THE BOOK ON    ')
        if cur.rowcount > c:
            cur.execute('insert into issbook values (%s,%s,%s,%s,%s,%s)',(d[0][0],d[0][1],b,d[0][3],issdate,retdate))
    con.commit()
    cur.close()
def id(a,b):
    cur=con.cursor()
    cur.execute('insert into stu values (%s,%s)',(a,b))
    if cur.rowcount == 1:
        messagebox.showinfo('','    INSERTED    ')
    con.commit()
    cur.close()
def allbook():
    cur = con.cursor()
    cur.execute('select * from book;')
    a = cur.fetchall()
    cur.close()
    return a
def add(a,b,c,d):
    cur = con.cursor()
    cur.execute('select * from book where exists (select * from book where bcode = %s and bname= %s and btype=%s)',(a,b,d))
    e=cur.fetchall()
    if e != []:
        cur.execute('select * from book where exists (select * from book where  bname= %s and btype=%s)', (b, d))
        g = cur.fetchall()
        if str(b) == str(g[0][1]) and str(d) == str(g[0][3]):
            cur.execute('update book set copies = copies + %s where bcode = %s and bname= %s and btype=%s;',(c,a,b,d))
            cur.execute('select * from book where bcode = %s',(a,))
            f=cur.fetchall()
            if int(f[0][2])>int(c):
                messagebox.showinfo('', '    UPDATED    ')
            con.commit()
    else:
        cur.execute('insert into book values (%s,%s,%s,%s)',(a,b,c,d))
        con.commit()
        messagebox.showinfo('','    INSERTED    ')
    cur.close()
def dele(a,b):
    cur = con.cursor()
    cur.execute('select * from book where bcode = %s',(a,))
    c=cur.fetchall()
    print(c)
    if int(c[0][2])==int(b):
        cur.execute('delete from book where bcode = %s',(a,))
        con.commit()
        messagebox.showinfo('','    DELETED SUCCESSFULLY    ')
    elif c==[]:
        messagebox.showinfo('', '    INVALID NUMBER    ')
    else:
        cur.execute('update book set copies = copies - %s where bcode = %s',(b,a))
        con.commit()
        messagebox.showinfo('','    DELETED SUCCESSFULLY    ')
    cur.close()
def isbook():
    cur = con.cursor()
    cur.execute('select * from issbook')
    a=cur.fetchall()
    cur.close()
    return a
def iss_sear(a,b):
    if a == '' or b == '0' :
        cur = con.cursor()
        cur.execute('select * from issbook;')
        c = cur.fetchall()
        cur.close()
        return c
    else :
        cur = con.cursor()
        cur.execute('select * from issbook where bname = %s or bcode = %s',(a,b))
        c = cur.fetchall()
        cur.close()
        return c
def stu():
    cur = con.cursor()
    cur.execute('select * from stu')
    c = cur.fetchall()
    cur.close()
    return c
def stu_sear(a):
    if a == '' :
        cur = con.cursor()
        cur.execute('select * from stu')
        c = cur.fetchall()
        cur.close()
        return c
    else :
        cur = con.cursor()
        cur.execute('select * from stu where stun = %s',(a,))
        c = cur.fetchall()
        cur.close()
        return c