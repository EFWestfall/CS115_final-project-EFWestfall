'''
These are the functions for my final project code
Since the snowfall for most of the ski locations is very low, I have added a test ski hill that has a changeable amount of snow to test the code.
In addition, Schweitzer has not updated any of it's data in a way that can be read through my website scraping thus all of the schweitzer code has been commented out. 
'''

import tkinter as tk #allows me to open a window with illustrations etc
from urllib.request import urlopen #allows for importing/accessing websites 
from bs4 import BeautifulSoup #allows for website scraping 

def readWebsites():
    lookoutLink = "https://skilookout.com/snow-report/"
    lookoutWebsite = urlopen(lookoutLink).read().decode('utf-8') #reads and decodes the html into text 
    lookoutText = BeautifulSoup(lookoutWebsite, 'html.parser') 
    lookoutSnow = float(
        lookoutText.find('span', class_='value').text.replace('″', "") #finds and returns the value of the 24hr snowfall as a float and strips anything after the value 
    )

    '''schweitzerLink = "https://www.schweitzer.com/mountain-info/mountain-report"
    schweitzerWebsite = urlopen(schweitzerLink).read().decode('utf-8')
    schweitzerText = BeautifulSoup(schweitzerWebsite, 'html.parser')
    schweitzerSnow = schweitzerText.find('h2', class_='LabelUnitToggle_label__PRGey').text
    if schweitzerSnow == "--":
        schweitzerSnow = '0'
    '''
    
    silverMountainLink = "https://www.silvermt.com/conditions"
    silverMountainWebsite = urlopen(silverMountainLink).read().decode('utf-8')
    silverMountainText = BeautifulSoup(silverMountainWebsite, 'html.parser')
    for tile in silverMountainText.select("div.stat-tile"):
        if "Last 24 Hours" in tile.get_text(" ", strip=True): #makes sure the 24hr snowfall is read instead of the first value that is a div.stat-tile
            silverMountainSnow = float( 
                tile.select_one(".stat-tile__value").get_text(strip=True).replace('in.', "")
            )
            break

    testSkiHill = float(4) #this value allows for testing of the code without having to wait for snow to fall
    
    return lookoutSnow, silverMountainSnow, testSkiHill #, schweitzerSnow
    
        
def compareSkiLocations(lookoutSnow, silverMountainSnow, testSkiHill): #, schweitzerSnow):
    if lookoutSnow > silverMountainSnow and lookoutSnow > testSkiHill: #and lookoutSnow > schweitzerSnow:
        return lookoutSnow
    elif silverMountainSnow > lookoutSnow and silverMountainSnow > testSkiHill: #and silverMountainSnow > schweitzerSnow:
        return silverMountainSnow
    elif testSkiHill > lookoutSnow and testSkiHill > silverMountainSnow: #and testSkiHill > schweitzerSnow:
        return testSkiHill
    else:
        return 0 
    '''elif schweitzerSnow > lookoutSnow and schweitzerSnow > silverMountainSnow and schweitzerSnow > testSkiHill:
            return schweitzerSnow'''

def sk8BallAnswer(lookoutSnow, silverMountainSnow, testSkiHill): #, schweitzerSnow):
    snowAmount = compareSkiLocations(lookoutSnow, silverMountainSnow, testSkiHill) #, schweitzerSnow) renamed so i didn't have to type is out a ton of times

    if float(snowAmount) <= 3:
        return "unfortunately"
    elif float(snowAmount) <= 8:
        return "maybe"
    elif float(snowAmount) > 8:
        return "fake illness"
        
def bestSkiLocation(lookoutSnow, silverMountainSnow, testSkiHill):
    if lookoutSnow > silverMountainSnow and lookoutSnow > testSkiHill: # and lookoutSnow > schweitzerSnow
        return "Lookout Pass"
    elif silverMountainSnow > lookoutSnow and silverMountainSnow > testSkiHill: # and silverMountainSnow > schweitzerSnow
        return "Silver Mountain"
    elif testSkiHill > lookoutSnow and testSkiHill > silverMountainSnow: # and testSkiHill > schweitzerSnow
        return "Test Ski Hill"
    return "All ski locations have the same amount of snow."
    '''elif schweitzerSnow > lookoutSnow and schweitzerSnow > silverMountainSnow and schweitzerSnow > testSkiHill
        return "Schweitzer"'''
