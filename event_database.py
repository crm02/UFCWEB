import sqlite3
import Noche
from bs4 import BeautifulSoup
import requests

<<<<<<< HEAD
print(beautifulSoup.blue_fighter_pics)

conn = sqlite3.connect('eventBase')
=======
source = requests.get('https://www.ufc.com/event/ufc-fight-night-september-13-2025').text
soup2 = BeautifulSoup(source, 'lxml')

#print(Noche.blue_fighter_pics)
#print(Noche.event_name)

RED_NAMES = 'c-listing-fight__corner-name c-listing-fight__corner-name--red'
BLUE_NAMES = 'c-listing-fight__corner-name c-listing-fight__corner-name--blue'

#blue_figher_names = 

blue_fighters =Noche.get_fighters_in_blue(soup2,BLUE_NAMES)

print(blue_fighters)


conn = sqlite3.connect('UFCNoche.db')
cur = conn.cursor()


create = '''CREATE TABLE IF NOT EXISTS Noche(fight_id PRIMARY KEY INTEGER NOT NULL, event_name TEXT NOT NULL, red_figher
TEXT NOT NULL, blue_fighter TEXT NOT NULL, red_image TEXT, blue_image TEXT)'''
cur.execute(create)

def insert_into(red_name,blue_name,)
>>>>>>> 0ec89b3c83e51db08df4c011dc09d1a9022b3fa3
