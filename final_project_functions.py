'''These are the funcations for my final project code'''
import requests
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
    schweitzerSnow = schweitzerText.find('span', class_='strong--"').text'''

    silverMountainLink = "https://www.silvermt.com/conditions"
    silverMountainWebsite = urlopen(silverMountainLink).read().decode('utf-8')
    silverMountainText = BeautifulSoup(silverMountainWebsite, 'html.parser')
    silverMountainSnow = silverMountainText.find('span', class_='24h_Summit').text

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
        


print(readWebsites())