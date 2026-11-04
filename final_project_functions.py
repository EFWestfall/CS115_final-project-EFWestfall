'''These are the funcations for my final project code'''
import requests
from bs4 import BeautifulSoup #allows for website scraping: reading text not HTML code

def readWebsites():
    lookoutLink = "https://skilookout.com/snow-report/"
    lookout = requests.get(lookoutLink)
    soup = BeautifulSoup(lookout.text, 'html.parser')
    print(soup.get_text())

    return soup
    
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
        


