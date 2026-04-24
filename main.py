import tkinter as tk

def click(x):
    e.insert(tk.END, x)

def clr():
    e.delete(0, tk.END)

def eq():
    try:
        e.insert(tk.END, "=" + str(eval(e.get())))
    except:
        e.delete(0, tk.END)

r = tk.Tk()
e = tk.Entry(r, width=20)
e.grid(row=0, column=0, columnspan=4)

btns = "789/456*123-0.=+"
row=1; col=0
for b in btns:
    tk.Button(r,text=b,width=5,command=lambda x=b: eq() if x=="=" else click(x)).grid(row=row,column=col)
    col+=1
    if col>3: col=0; row+=1

tk.Button(r,text="C",width=20,command=clr).grid(row=row,column=0,columnspan=4)
r.mainloop()
