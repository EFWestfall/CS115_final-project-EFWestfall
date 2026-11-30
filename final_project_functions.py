'''These are the funcations for my final project code'''
#import requests
import tkinter as tk
from urllib.request import urlopen #allows for website scraping
#from bs4 import BeautifulSoup

def readWebsites():
    lookoutLink = "https://skilookout.com/snow-report/"
    lookoutWebsite = urlopen(lookoutLink).read().decode('utf-8')
    lookoutText = BeautifulSoup(lookoutWebsite, 'html.parser')
    lookoutSnow = lookoutText.find('span', class_='value').text

    '''schweitzerLink = "https://www.schweitzer.com/mountain-info/mountain-report"
    schweitzerWebsite = urlopen(schweitzerLink).read().decode('utf-8')
    schweitzerText = BeautifulSoup(schweitzerWebsite, 'html.parser')
    schweitzerSnow = schweitzerText.find('h2', class_='LabelUnitToggle_label__PRGey').text
    if schweitzerSnow == "--":
        schweitzerSnow = '0"'
    '''
    
    silverMountainLink = "https://www.silvermt.com/conditions"
    silverMountainWebsite = urlopen(silverMountainLink).read().decode('utf-8')
    silverMountainText = BeautifulSoup(silverMountainWebsite, 'html.parser')
    for tile in silverMountainText.select("div.stat-tile"):
        if "Last 24 Hours" in tile.get_text(" ", strip=True):
            silverMountainSnow = tile.select_one(".stat-tile__value").get_text(strip=True)
            break
    
    return lookoutSnow, silverMountainSnow #, schweitzerSnow
    
def getUserInput():
    userPrefer = input("What is your prefered local ski hill? ").lower().strip()
    lookoutPass = userPrefer in ['lookout']
    silverMountain = userPrefer in ['silver']
    schweitzer = userPrefer in ['schweitzer']

    if userPrefer == lookoutPass: 
        return lookoutPass
    elif userPrefer == silverMountain:
        return silverMountain
    elif userPrefer == schweitzer:
        return schweitzer
    else:
        print('This ski location is not in the database, please enter another location.')
        
def compareSkiLocations(lookoutSnow, silverMountainSnow): #, schweitzerSnow):
    if lookoutSnow > silverMountainSnow: #and lookoutSnow > schweitzerSnow:
        return lookoutSnow
    elif silverMountainSnow > lookoutSnow: #and silverMountainSnow > schweitzerSnow:
        return silverMountainSnow
    #elif schweitzerSnow > lookoutSnow and schweitzerSnow > silverMountainSnow:
        #return schweitzerSnow
    else:
        return "All ski locations have the same amount of snow." 

def openSkiWindow(): 
    skiWindow = tk.Tk()
    skiWindow.title("Magic Sk8 Ball")
    skiWindow.geometry("1000x800")
    skiWindow.configure(bg="lightblue")
    shouldWorkButton = tk.Button(skiWindow, text= "Should I go to work today?", command=compareSkiLocations)
    shouldWorkButton.pack(pady=20)
    skiWindow.mainloop()

#def askSk8Ball():