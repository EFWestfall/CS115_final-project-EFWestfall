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
skiWindow.configure(bg="light blue")
eightBall = tk.PhotoImage(file="Magic_eight_ball.png").subsample(2, 2) #image for 8 ball
ballTextLabel = tk.Label(
    skiWindow,
    image=eightBall,
    text="ask me",
    compound="center",
    font=("Arial", 13),
    fg="blue",
    bg="light blue",
    justify="center"
)
ballTextLabel.place(x=250, y=100)

def showSk8BallAnswer():
    lookoutSnow, silverMountainSnow, testSkiHill = final_project_functions.readWebsites()
    answer = final_project_functions.sk8BallAnswer(
        lookoutSnow, silverMountainSnow, testSkiHill
    )

    if answer in ("maybe", "fake illness"):
        location = final_project_functions.bestSkiLocation(
            lookoutSnow, silverMountainSnow, testSkiHill
        )
        answer = f"{answer}\nbest ski hill: {location}"

    ballTextLabel.config(text=answer)

windowTextLabel = tk.Label( #info for the window text
    skiWindow,
    text="The Magic Sk8 Ball speaks no lies",
    font=("Old English Text MT", 20),  
    fg="black",
    bg="light blue"
)
windowTextLabel.place(x=275, y=30)
shouldWorkButton = tk.Button(
    skiWindow,
    text="Should I go to work today?",
    font=("Old English Text MT", 13),
    fg="black",
    command=showSk8BallAnswer
)
shouldWorkButton.place(x=390, y=600)
skiWindow.mainloop()
