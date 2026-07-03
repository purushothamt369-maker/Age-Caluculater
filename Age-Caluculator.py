#This line will import tkinter but when using it in the program it is used as tk because we have give import tkinter as tk that as tk will make the program right with no errors if we give tk in place of tkinter we can use any random name for the tkinter or an random midule but we have use as method .
import tkinter as tk
#This line will import datetime module from datetime this module will show you the date like if you write or type varname=datetime.now().year/date/microsecond/time/day/month/second/hour/second/minuite it shows them in integer format averything in integer format but if do not mention any of these with a dot before you write all the things I mention It would be an error then if you do not give the list not entire any one of them it will show everything. 
from datetime import datetime
#This is a function were the caluculation of the age happens and the result is stored in label calle labelg
def caluclate_age():
    birth_year=entry.get()
    birth_year=int(birth_year)
    current_year=datetime.now().year
    current_year=int(current_year)
    age=current_year-birth_year
    labelg.config(text=f"your age is:{age} years")
    #This line will create the screen
root=tk.Tk()
#This line will will set the screen width and height.
root.geometry("900x900")
#This line will set the screen the given baground colour.
root.config(bg="Blue")
#This line will create a title for the game
root.title("Age Caluculater")

# This commented line will show the correct screen size no enabling to fullscreen when using this specific line in the given code or any program.
#root.resizable(False,False)
# this line will create a button whith a command that will make it show the age I mean the caluculated user given age.
button=tk.Button(root,bg="green",text="Caluculate",command=caluclate_age)
# This line will create an entry widget for the user to enter their age.
entry=tk.Entry(root,bg="green",text="")
# This line will create a label that will create a label that will title of the game
outputd=tk.Label(root,bg="green",text="Caluculate age " \
"Enter your age.")

# These lines will place the given variables
button.place(x=600,y=450)
entry.place(x=587,y=404)
outputd.place(x=565,y=307)

# This line will create a label that will show the calluculated age and the placement             
labelg=tk.Label(root,bg="blue",text="")
labelg.place(x=599,y=497)
# This line will hold the screen
root.mainloop()