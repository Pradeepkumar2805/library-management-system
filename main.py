import tkinter as t
from tkinter import ttk as tk
import sqlmain

def stu():
    win=t.Frame(mainwin,width=1280,height=720)
    win.place(x=0,y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l1 = t.Label(win, image=p, border=0)
    l1.image=p
    l1.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text="STUDENT'S TAB", relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=315, y=35)

    b1=t.Button(f1,text='To Display All Books',width=30,height=3,relief='groove',command=abook,bg='#1E90FF')
    b1.place(x=130,y=150)
    b2=t.Button(f1,text='To Reserve A Book',width=30,height=3,relief='groove',command=res,bg='#1E90FF')
    b2.place(x=530,y=310)
    b3=t.Button(f1,text='To Create  A ID',width=30,height=3,relief='groove',command=cre,bg='#1E90FF')
    b3.place(x=530,y=150)
    b4=t.Button(f1,text='Exit',width=30,height=3,relief='groove',command=win.destroy,bg='#1E90FF')
    b4.place(x=130,y=310)

def abook():
    def get():
        i1=e1.get()
        i2=e2.get()
        if i1=='':
            l3.configure(text='Enter a valid book name')
        if int(i2)==0:
            l4.configure(text='Enter a valid book code')
        else:
            e1.delete(0,t.END)
            e2.delete(0,t.END)
            l3.configure(text='')
            l4.configure(text='')
            for y in tab.get_children():
                tab.delete(y)
            for x in sqlmain.avabook_sear(i1,i2):
                tab.insert(parent='', index='end', values=x)

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l1 = t.Label(win, image=p, border=0)
    l1.image = p
    l1.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='DISPLAYING ALL BOOKS', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=250, y=35)

    tab = tk.Treeview(f1, columns=('a', 'b', 'c', 'd'), show='headings',height=8)

    tab.column('a', anchor='center', width=130)
    tab.column('b', anchor='center', width=130)
    tab.column('c', anchor='center', width=130)
    tab.column('d', anchor='center', width=130)

    tab.heading('a', text='BOOK CODE', anchor='center')
    tab.heading('b', text='BOOK NAME', anchor='center')
    tab.heading('c', text='COPIES', anchor='center')
    tab.heading('d', text='TYPE', anchor='center')

    for x in sqlmain.avabook():
        tab.insert(parent='', index='end', values=x)

    l1 = t.Label(f1, text='Enter The Book Name :', bg='#FFFFFF')
    l1.place(x=210,y=300)
    l2 = t.Label(f1, text='Enter The Book Code :',bg='#FFFFFF')
    l2.place(x=210,y=350)
    l3 = t.Label(f1, text='',bg='#FFFFFF')
    l3.place(x=450, y=320)
    l4=t.Label(f1,text='',bg='#FFFFFF')
    l4.place(x=450,y=370)
    num = t.IntVar()
    var = t.StringVar()

    e1 = t.Entry(f1, textvariable=var, width=40)
    e1.place(x=450, y=300)
    e2 = t.Entry(f1, textvariable=num,width=40)
    e2.place(x=450, y=350)

    tab.place(x=190,y=100)

    b = t.Button(f1, text='CONFIRM', width=30, height=2, relief='groove', bg='#1E90FF', command=get)
    b.place(x=210, y=400)
    b1=t.Button(f1,text='EXIT',width=30,height=2,relief='groove',command=win.destroy,bg='#1E90FF')
    b1.place(x=470, y=400)
def res():
    def get():
        i1=e1.get()
        i2=e2.get()
        i3=e3.get()
        if int(i1)==0:
            l3.configure(text='Enter a valid book code')
        if i2=='':
            l4.configure(text='Enter a valid name')
        if i3=='':
            l5.configure(text='Enter a valid name')
        else:
            sqlmain.res(i1,i2,i3)

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image=p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='RESERVE A BOOK', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=300, y=35)

    l1 = t.Label(f1, text='Enter The Book Code :',bg='#FFFFFF')
    l1.place(x=210, y=150)
    l2 = t.Label(f1, text='Enter Your Name :',bg='#FFFFFF')
    l2.place(x=210,y=230)
    l3 = t.Label(f1, text='Enter Your Password :', bg='#FFFFFF')
    l3.place(x=210, y=310)
    l3 = t.Label(f1, text='',bg='#FFFFFF')
    l3.place(x=450, y=170)
    l4 = t.Label(f1, text='', bg='#FFFFFF')
    l4.place(x=450, y=250)
    l5 = t.Label(f1, text='', bg='#FFFFFF')
    l5.place(x=450, y=330)

    var1=t.StringVar()
    var2= t.StringVar()
    num=t.IntVar()

    e1 = t.Entry(f1, textvariable=num,width=40)
    e2 = t.Entry(f1, textvariable=var1, width=40)
    e3 = t.Entry(f1, textvariable=var2, width=40)
    
    e1.place(x=450, y=150)
    e2.place(x=450, y=230)
    e3.place(x=450, y=310)

    b=t.Button(f1,text='CONFIRM',width=30,height=2,relief='groove',bg='#1E90FF',command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)

def cre():
    def get():
        i1=e1.get()
        i2=e2.get()
        if i1=='':
            l3.configure( text='Enter a valid name')
        if i2=='':
            l4.configure(text='Enter a valid password')
        else:
            sqlmain.id(i1,i2)

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image=p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='CREATE AN ID', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=330, y=35)

    l1 = t.Label(f1, text='Enter Your Name :',bg='#FFFFFF')
    l1.place(x=210, y=250)
    l2 = t.Label(f1, text='Enter Your New Password :',bg='#FFFFFF')
    l2.place(x=210,y=170)
    l3 = t.Label(f1, text='',bg='#FFFFFF')
    l3.place(x=450, y=270)
    l4 = t.Label(f1, text='', bg='#FFFFFF')
    l4.place(x=450, y=190)

    var1=t.StringVar()
    var2=t.StringVar()

    e1 = t.Entry(f1, textvariable=var1,width=40)
    e2 = t.Entry(f1, textvariable=var2, width=40)
    
    e1.place(x=450, y=250)
    e2.place(x=450, y=170)

    b=t.Button(f1,text='CONFIRM',width=30,height=2,relief='groove',bg='#1E90FF',command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)

def pas():
    def get():
        i = e.get()
        if i == '123':
            teac()
        else:
            l2.configure(text='Incorrect password')

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l= t.Label(win, image=p, border=0)
    l.image=p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='VERIFICATION', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=330, y=35)
    l1=t.Label(f1,text='Enter The Password :',bg='#FFFFFF')
    l1.place(x=210,y=170)
    l2=t.Label(f1, text='', bg='#FFFFFF')
    l2.place(x=450, y=190)

    var=t.StringVar()

    e=t.Entry(f1,textvariable=var,width=40)
    e.place(x=450, y=170)

    b = t.Button(f1, text='CONFIRM', width=30, height=2, relief='groove', bg='#1E90FF', command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)
def teac():
    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image=p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text="LIBRARIAN'S TAB", relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=310, y=35)

    b1 = t.Button(f1,text='To Display All Books',width=30,height=3,relief='groove',command=allbook,bg='#1E90FF')
    b1.place(x=130,y=150)
    b2 = t.Button(f1,text='To Insert A Book',width=30,height=3,relief='groove',command=insert,bg='#1E90FF')
    b2.place(x=530,y=270)
    b3 = t.Button(f1,text='To Remove books',width=30,height=3,relief='groove',command=dele,bg='#1E90FF')
    b3.place(x=530,y=150)
    b4 = t.Button(f1,text='To Display Issued Books',width=30,height=3,relief='groove',command=dib,bg='#1E90FF')
    b4.place(x=130, y=270)
    b5 = t.Button(f1,text='To Display Student details',width=30,height=3,relief='groove',command=Stu,bg='#1E90FF')
    b5.place(x=130, y=380)
    b6 = t.Button(f1, text='Exit', width=30, height=3, relief='groove', command=win.destroy, bg='#1E90FF')
    b6.place(x=530, y=380)
def allbook():
    def get():
        i1= e1.get()
        i2= e2.get()
        if i1 == '':
            l3.configure(text='Enter a valid book name')
        elif int(i2) == 0:
            l4.configure(text='Enter a valid book name')
        else:
            sqlmain.avabook_sear(i1,i2)

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image = p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='DISPLAYING ALL BOOKS', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=270, y=35)

    tab = tk.Treeview(f1, columns=('a', 'b', 'c', 'd'), show='headings',height=8)

    tab.column('a', anchor='center', width=130)
    tab.column('b', anchor='center', width=130)
    tab.column('c', anchor='center', width=130)
    tab.column('d', anchor='center', width=130)

    tab.heading('a', text='BOOK CODE', anchor='center')
    tab.heading('b', text='BOOK NAME', anchor='center')
    tab.heading('c', text='COPIES', anchor='center')
    tab.heading('d', text='TYPE', anchor='center')

    for x in sqlmain.allbook():
        tab.insert(parent='', index='end', values=x)

    l1 = t.Label(f1, text='Enter The Book Name :', bg='#FFFFFF')
    l1.place(x=210, y=350)
    l2 = t.Label(f1, text='Enter The Book Code :', bg='#FFFFFF')
    l2.place(x=210, y=310)
    l3 = t.Label(f1, text='',bg='#FFFFFF')
    l3.place(x=450, y=370)
    l4 = t.Label(f1, text='', bg='#FFFFFF')
    l4.place(x=450, y=330)

    num = t.IntVar()
    var = t.StringVar()

    e1 = t.Entry(f1, textvariable=var, width=40)
    e1.place(x=450, y=350)
    e2 = t.Entry(f1, textvariable=num, width=40)
    e2.place(x=450, y=310)

    tab.place(x=190,y=100)

    b = t.Button(f1, text='CONFIRM', width=30, height=2, relief='groove', bg='#1E90FF', command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)
def insert():
    def get():
        i1 = e1.get()
        i2 = e2.get()
        i3 = e3.get()
        i4 = e4.get()
        if int(i1)==0:
            l4.configure(text='Enter a valid book code')


        sqlmain.add(i1, i2, i3, i4)
    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)

    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image = p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='INSERT A BOOK', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=310, y=35)

    l1=t.Label(f1,text='Enter The Book Code :',bg='#FFFFFF')
    l1.place(x=210,y=110)
    l2= t.Label(f1, text='Enter The Book Name :',bg='#FFFFFF')
    l2.place(x=210, y=180)
    l3= t.Label(f1, text='Enter The No Of Copies :',bg='#FFFFFF')
    l3.place(x=210, y=250)
    l4= t.Label(f1, text='Enter The Book Type :',bg='#FFFFFF')
    l4.place(x=210,y=320)
    l5= t.Label(f1, text='', bg='#FFFFFF')
    l5.place(x=210, y=130)
    l6= t.Label(f1, text='', bg='#FFFFFF')
    l6.place(x=210, y=200)
    l7= t.Label(f1, text='', bg='#FFFFFF')
    l7.place(x=210, y=270)
    l8= t.Label(f1, text='', bg='#FFFFFF')
    l8.place(x=210, y=340)


    num1 = t.IntVar()
    num2 = t.IntVar()
    var1 = t.StringVar()
    var2 = t.StringVar()

    e1= t.Entry(f1,textvariable=num1,width=40)
    e1.place(x=450,y=110)
    e2= t.Entry(f1, textvariable=var1,width=40)
    e2.place(x=450, y=180)
    e3= t.Entry(f1,textvariable=num2,width=40)
    e3.place(x=450, y=250)
    e4= t.Entry(f1,textvariable=var2,width=40)
    e4.place(x=450,y=320)

    b=t.Button(f1,text='CONFIRM',width=30,height=2,relief='groove',bg='#1E90FF',command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)
def dele():
    def get():
        i1=e1.get()
        i2=e2.get()
        if int(i1)==0:
            l3.configure(text='Enter a Valid Book Code')
        if int(i2)==0:
            l4.configure(text='Enter a Valid Number')
        else:
            sqlmain.dele(i1,i2)

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)
    p = t.PhotoImage(file='new_2-modified.png')

    l = t.Label(win, image=p, border=0)
    l.image = p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='REMOVING BOOKS', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=300, y=35)

    l1 = t.Label(f1, text='Enter The Book Code :', bg='#FFFFFF')
    l1.place(x=210, y=170)
    l2=t.Label(f1,text='Enter No Of Books :',bg='#FFFFFF')
    l2.place(x=210,y=250)
    l3= t.Label(f1, text='', bg='#FFFFFF')
    l3.place(x=450, y=190)
    l4= t.Label(f1, text='', bg='#FFFFFF')
    l4.place(x=450, y=270)

    num =t.IntVar()
    num1=t.IntVar()

    e1=t.Entry(f1,textvariable=num,width=40)
    e1.place(x=450,y=170)
    e2=t.Entry(f1,textvariable=num1,width=40)
    e2.place(x=450,y=250)

    b = t.Button(f1, text='CONFIRM', width=30, height=2, relief='groove', bg='#1E90FF', command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)
def dib():
    def get():
        i1 = e1.get()
        i2 = e2.get()
        if i1 == '':
            l3.configure(text='Enter a valid book name')
        if i2 == 0:
            l4.configure( text='Enter a valid book code')
        else:
            for x in tab.get_children():
                tab.delete(x)
            for y in sqlmain.iss_sear(i1, i2):
                tab.insert(parent='', index='end', values=y)
    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)
    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image = p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='ALL ISSUED BOOKS', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=300, y=35)

    tab = tk.Treeview(f1, columns=('a', 'b', 'c', 'd','e','f'), show='headings',height=8)

    tab.column('a', anchor='center', width=130)
    tab.column('b', anchor='center', width=130)
    tab.column('c', anchor='center', width=130)
    tab.column('d', anchor='center', width=130)
    tab.column('e', anchor='center', width=130)
    tab.column('f', anchor='center', width=130)

    tab.heading('a', text='BOOK CODE', anchor='center')
    tab.heading('b', text='BOOK NAME', anchor='center')
    tab.heading('c', text='STUDENT NAME', anchor='center')
    tab.heading('d', text='TYPE', anchor='center')
    tab.heading('e', text='ISSUED DATE', anchor='center')
    tab.heading('f', text='RETURN DATE', anchor='center')

    for x in sqlmain.isbook():
        tab.insert(parent='', index='end', values=x)

    l1 = t.Label(f1, text='Enter The Book Name :', bg='#FFFFFF')
    l1.place(x=210, y=300)
    l2 = t.Label(f1, text='Enter The Book Code :', bg='#FFFFFF')
    l2.place(x=210, y=350)
    l3 = t.Label(f1, text='',bg='#FFFFFF')
    l3.place(x=450, y=320)
    l4 = t.Label(f1, text='', bg='#FFFFFF')
    l4.place(x=450, y=370)

    num = t.IntVar()
    var = t.StringVar()

    e1 = t.Entry(f1, textvariable=var, width=40)
    e1.place(x=450, y=300)
    e2 = t.Entry(f1, textvariable=num, width=40)
    e2.place(x=450, y=350)

    tab.place(x=60, y=100)

    b = t.Button(f1, text='CONFIRM', width=30, height=2, relief='groove', bg='#1E90FF', command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)

def Stu():
    def get():
        i1 = e1.get()
        if i1=='':
            l2.configure(text='Enter A Valid Student Name')
        else:
            for x in tab.get_children():
                tab.delete(x)
            for x in sqlmain.stu_sear(i1):
                tab.insert(parent='', index='end', values=x)

    win = t.Frame(mainwin, width=1280, height=720)
    win.place(x=0, y=0)
    p = t.PhotoImage(file='new_2-modified.png')
    l = t.Label(win, image=p, border=0)
    l.image = p
    l.place(x=0, y=0)

    f1 = t.Frame(win, bg='#FFFFFF', width='897', height='500')
    f1.pack(padx=320, pady=180)

    l = t.Label(f1, text='ALL STUDENTS', relief='flat', bg='#FFFFFF', font='bold 25')
    l.place(x=325, y=35)

    tab = tk.Treeview(f1, columns=('a', 'b'), show='headings', height=8)

    tab.column('a', anchor='center', width=130)
    tab.column('b', anchor='center', width=130)

    tab.heading('a', text='BOOK CODE', anchor='center')
    tab.heading('b', text='BOOK NAME', anchor='center')

    for x in sqlmain.stu():
        tab.insert(parent='', index='end', values=x)

    l1 = t.Label(f1, text="Enter The Student's Name :", bg='#FFFFFF')
    l1.place(x=210, y=350)
    l2 = t.Label(f1, text='',bg='#FFFFFF')
    l2.place(x=450, y=370)

    var = t.StringVar()

    e1 = t.Entry(f1, textvariable=var, width=40)
    e1.place(x=450, y=350)

    tab.place(x=320,y=100)

    b = t.Button(f1, text='CONFIRM', width=30,height=2, relief='groove', bg='#1E90FF', command=get)
    b.place(x=210, y=400)
    b1 = t.Button(f1, text='EXIT', width=30, height=2, relief='groove', command=win.destroy, bg='#1E90FF')
    b1.place(x=470, y=400)

mainwin = t.Tk()
mainwin.title('library management application')
mainwin.geometry('1280x720')
mainwin.attributes("-fullscreen",True)

p=t.PhotoImage(file='new_2-modified.png')
l1=t.Label(mainwin,image=p,border=0)
l1.place(x=0,y=0)

f1 = t.Frame(mainwin, bg='#FFFFFF', width='900', height='500')
f1.pack(padx=320,pady=180)

l=t.Label(f1,text='LIBRARY  MANAGEMENT',relief='flat',bg='#FFFFFF',font='bold 25')
l.place(x=260,y=35)

p1 = t.PhotoImage(file='new_1.png')
l = t.Label(f1, image=p1, border=0)
l.place(x=450, y=110)

b1=t.Button(f1,text='Student',width=30,height=3,relief='groove',command=stu,bg='#1E90FF')
b1.place(x=100,y=140)
b2=t.Button(f1,text='Librarian',width=30,height=3,relief='groove',command=pas,bg='#1E90FF')
b2.place(x=100,y=240)
b3=t.Button(f1,text='Exit',width=30,height=3,relief='groove',command=mainwin.destroy,bg='#1E90FF')
b3.place(x=100,y=340)

mainwin.mainloop()