'''
Elyse Westfall 
December 7, 2026
This program creates a window using tkinter which has an interactive button that will change the text of the 8 ball based on the snowfall amounts.
The potential answers of the 8 ball are "unfortunately", "maybe", and "fake illness"(meaning don't go to work).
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
    justify="center" #allows me to center the text over the image no matter the length of the text
)
ballTextLabel.place(x=250, y=100)

def showSk8BallAnswer():
    '''This function changes the 8 ball answer when the button is pressed.
    It also calls the functions that read the websites and compare the snowfall amounts, so the best ski location can be returned.'''
    lookoutSnow, silverMountainSnow, testSkiHill = final_project_functions.readWebsites()
    answer = final_project_functions.sk8BallAnswer(
        lookoutSnow, silverMountainSnow, testSkiHill
    )

    if answer in ("maybe", "fake illness"): #if the answer is maybe or fake illness, the 8 ball will tell the user which location has the most snowfall
        location = final_project_functions.bestSkiLocation(
            lookoutSnow, silverMountainSnow, testSkiHill
        )
        answer = f"{answer}\nbest ski hill: {location}"

    ballTextLabel.config(text=answer)

windowTextLabel = tk.Label( #makes a label for the window title
    skiWindow,
    text="Ask the Magic Sk8 Ball it bears nothing but truth",
    font=("Old English Text MT", 20),  
    fg="black",
    bg="light blue"
)
windowTextLabel.place(x=200, y=30) #positions the window title 
shouldWorkButton = tk.Button( #makes the button, and its command
    skiWindow,
    text="Should I go to work today?",
    font=("Old English Text MT", 13),
    fg="black",
    command=showSk8BallAnswer #calls on the function that will change the 8 ball answer when the button is pressed
)
shouldWorkButton.place(x=390, y=600) #places the button in the window
skiWindow.mainloop()
