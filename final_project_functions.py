'''
These are the functions for my final project code
since the snowfall for most of the ski locations is very low, I have added a test ski hill that has a changeable amount of snow to test the code.
'''

import tkinter as tk
from urllib.request import urlopen #allows for website scraping
from bs4 import BeautifulSoup #allows for website scraping 

def readWebsites():
    lookoutLink = "https://skilookout.com/snow-report/"
    lookoutWebsite = urlopen(lookoutLink).read().decode('utf-8')
    lookoutText = BeautifulSoup(lookoutWebsite, 'html.parser')
    lookoutSnow = float(
        lookoutText.find('span', class_='value').text.replace('″', "")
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
        if "Last 24 Hours" in tile.get_text(" ", strip=True):
            silverMountainSnow = float(
                tile.select_one(".stat-tile__value")
                .get_text(strip=True)
                .replace('"', "")
                .replace('″', "")
                .replace('in.', "")
            )
            break

    testSkiHill = float(0) #this value allows for testing of the code without having to wait for snow to fall
    return lookoutSnow, silverMountainSnow, testSkiHill #, schweitzerSnow
    
        
def compareSkiLocations(lookoutSnow, silverMountainSnow, testSkiHill): #, schweitzerSnow):
    if lookoutSnow > silverMountainSnow and lookoutSnow > testSkiHill: #and lookoutSnow > schweitzerSnow:
        return lookoutSnow
    elif silverMountainSnow > lookoutSnow and silverMountainSnow > testSkiHill: #and silverMountainSnow > schweitzerSnow:
        return silverMountainSnow
    #elif schweitzerSnow > lookoutSnow and schweitzerSnow > silverMountainSnow:
        #return schweitzerSnow
    elif testSkiHill > lookoutSnow and testSkiHill > silverMountainSnow: #and testSkiHill > schweitzerSnow:
        return testSkiHill
    else:
        return "All ski locations have the same amount of snow." 

def sk8BallAnswer(lookoutSnow, silverMountainSnow, testSkiHill): #, schweitzerSnow):
    snowAmount = compareSkiLocations(lookoutSnow, silverMountainSnow, testSkiHill) #, schweitzerSnow)

    if snowAmount <= 3:
        return "unfortunately"
    elif snowAmount <= 8:
        return "maybe"
    else:
        return "fake illness"
        
def bestSkiLocation(lookoutSnow, silverMountainSnow, testSkiHill):
    if lookoutSnow > silverMountainSnow and lookoutSnow > testSkiHill:
        return "Lookout Pass"
    elif silverMountainSnow > lookoutSnow and silverMountainSnow > testSkiHill:
        return "Silver Mountain"
    elif testSkiHill > lookoutSnow and testSkiHill > silverMountainSnow:
        return "Test Ski Hill"
    return "Both ski locations have the same amount of snow."
    #elif compareSkiLocations() == readWebsites()[2]:
        #return "Schweitzer"
