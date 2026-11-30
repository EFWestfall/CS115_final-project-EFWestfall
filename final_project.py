'''
Elyse Westfall 
December 13, 2026
This is the code for my final project.
'''

import final_project_functions
import tkinter as tk

skiWindow = tk.Tk()
skiWindow.title("Magic Sk8 Ball")
skiWindow.geometry("1000x800")
skiWindow.configure(bg="lightblue")
canvas = tk.Canvas(skiWindow, width=400, height=400, bg="light blue")
canvas.place(x=300, y=50)
canvas.create_oval(50, 50, 350, 350, fill="dark blue", outline="dark blue", width= 80)
canvas.create_oval(175, 175, 225, 225, fill="black", outline="black", width= 70)
canvas.create_rectangle(185, 185, 215, 215, fill="light blue", outline="light blue", width=40)
canvas.create_text(200, 200, text="yes", font=("Arial", 13), fill="black")
shouldWorkButton = tk.Button(skiWindow, text= "Should I go to work today?") #command=final_project_functions.askSk8Ball)   
shouldWorkButton.place(x=420, y=500)
skiWindow.mainloop()
if userPrefer == lookoutPass