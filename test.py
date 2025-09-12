from bs4 import BeautifulSoup
from beautifulSoup import get_blue_fighter_picsblue_fighter_pics
import requests

soup = BeautifulSoup(f'https://www.google.com/search?client=firefox-b-1-d&q=python+requests+and+beautifulsoup','lxml')
class_name = 'c-listing-fight__corner-image--blue'
print(get_blue_fighter_pics(soup,class_name))
requests.help()