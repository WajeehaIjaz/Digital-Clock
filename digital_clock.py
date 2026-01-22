from tkinter import *
import datetime

def date_time():
    time=datetime.datetime.now()         # Get current date and time

 # Format time components
    hr=time.strftime('%I')
    min=time.strftime('%M')
    sec=time.strftime('%S')
    am=time.strftime("%p")

 # Format date components
    date=time.strftime('%d')
    month=time.strftime('%m')
    year=time.strftime('%y')
    day=time.strftime("%a")

# Update time labels with current values
    label_hr.config(text=hr)
    label_min.config(text=min)
    label_sec.config(text=sec)
    label_ampm.config(text=am)
    label_hr.after(200,date_time)  #function to run again after 200ms (keeps clock updating)
 
 # Update date labels with current values
    label_date.config(text=date)
    label_mon.config(text=month)
    label_year.config(text=year)
    label_day.config(text=day)

clock=Tk()
clock.title("*****Digital Clock*****")
clock.geometry("1000x500")
clock.config(bg="black")

# Hour display
label_hr=Label(clock,text="00",font=("Time New Roman",60,"bold"),bg="grey",fg="white")
label_hr.place(x=120,y=50,height=110,width=100)
label_hr_text=Label(clock,text="Hour",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_hr_text.place(x=120,y=190,height=40,width=100)

# Minutes display
label_min=Label(clock,text="00",font=("Time New Roman",60,"bold"),bg="grey",fg="white")
label_min.place(x=340,y=50,height=110,width=100)
label_min_text=Label(clock,text="Min.",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_min_text.place(x=340,y=190,height=40,width=100)

# Seconds display
label_sec=Label(clock,text="00",font=("Time New Roman",60,"bold"),bg="grey",fg="white")
label_sec.place(x=560,y=50,height=110,width=100)
label_sec_text=Label(clock,text="Sec.",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_sec_text.place(x=560,y=190,height=40,width=100)

# AM/PM display
label_ampm=Label(clock,text="00",font=("Time New Roman",50,"bold"),bg="grey",fg="white")
label_ampm.place(x=780,y=50,height=110,width=100)
label_ampm_text=Label(clock,text="AM/PM",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_ampm_text.place(x=780,y=190,height=40,width=100)

# Date display
label_date=Label(clock,text="00",font=("Time New Roman",60,"bold"),bg="grey",fg="white")
label_date.place(x=120,y=270,height=110,width=100)
label_date_text=Label(clock,text="Date",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_date_text.place(x=120,y=410,height=40,width=100)

# Month display
label_mon=Label(clock,text="00",font=("Time New Roman",60,"bold"),bg="grey",fg="white")
label_mon.place(x=340,y=270,height=110,width=100)
label_mon_text=Label(clock,text="Month",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_mon_text.place(x=340,y=410,height=40,width=100)

# Year display
label_year=Label(clock,text="00",font=("Time New Roman",60,"bold"),bg="grey",fg="white")
label_year.place(x=560,y=270,height=110,width=100)
label_year_text=Label(clock,text="Year",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_year_text.place(x=560,y=410,height=40,width=100)

# Day of week display
label_day=Label(clock,text="00",font=("Time New Roman",35,"bold"),bg="grey",fg="white")
label_day.place(x=780,y=270,height=110,width=100)
label_day_text=Label(clock,text="Day",font=("Time New Roman",20,"bold"),bg="grey",fg="white")
label_day_text.place(x=780,y=410,height=40,width=100)



date_time()          #start clock update cycle
clock.mainloop()