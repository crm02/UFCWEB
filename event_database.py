import sqlite3
import Noche
from bs4 import BeautifulSoup
import requests

source = requests.get('https://www.ufc.com/event/ufc-fight-night-september-13-2025').text
soup2 = BeautifulSoup(source, 'lxml')

#print(Noche.blue_fighter_pics)
#print(Noche.event_name)

RED_NAMES = 'c-listing-fight__corner-name c-listing-fight__corner-name--red'
BLUE_NAMES = 'c-listing-fight__corner-name c-listing-fight__corner-name--blue'

#blue_figher_names = 

blue_fighters =Noche.get_fighters_in_blue(soup2,BLUE_NAMES)
print(blue_fighters)
