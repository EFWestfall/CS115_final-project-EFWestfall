'''These are the funcations for my final project code'''
import requests
import tkinter as tk
from urllib.request import urlopen #allows for website scraping
from bs4 import BeautifulSoup

def readWebsites():
    lookoutLink = "https://skilookout.com/snow-report/"
    lookoutWebsite = urlopen(lookoutLink).read().decode('utf-8')
    lookoutText = BeautifulSoup(lookoutWebsite, 'html.parser')
    lookoutSnow = lookoutText.find('span', class_='value').text

    '''schweitzerLink = "https://www.schweitzer.com/mountain-info/mountain-report"
    schweitzerWebsite = urlopen(schweitzerLink).read().decode('utf-8')
    schweitzerText = BeautifulSoup(schweitzerWebsite, 'html.parser')
    schweitzerSnow = schweitzerText.find('strong', class_='strong').text'''

    silverMountainLink = "https://www.silvermt.com/conditions"
    headers = {"User-Agent": "SnowReportChecker/1.0"}
    response = requests.get(silverMountainLink, headers=headers, timeout=15)
    response.raise_for_status()
    silverMountainText = BeautifulSoup(response.text, 'html.parser')
    silverMountainSnowElement = silverMountainText.find('h3', class_='24h_Summit')
    silverMountainSnow = silverMountainSnowElement.text.strip()
    if not silverMountainSnow.strip('"').strip():
        silverMountainSnow = '0"'

    return lookoutSnow, silverMountainSnow
    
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
    skiWindow.mainloop()
    skiWindow.title("Magic Sk8 Ball")
    skiWindow.geometry("600x400")
    skiWindow.configure(bg="lightblue")
    shouldWorkButton = tk.Button(skiWindow, text= "Should I go to work today?")
    shouldWorkButton.pack(pady=20)

openSkiWindow()