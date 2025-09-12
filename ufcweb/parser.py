# This file holds our scraping functions.
from bs4 import BeautifulSoup



#def parse_card(html):
#    soup = BeautifulSoup(html,'lxml')
#
#    fighter_in_red = []
#    namesRed = 



def get_fighters_in_red(soup,class_name):
    fighters_in_red =[]
    namesRed = soup.find_all('div', class_=f'{class_name}')
    for names in namesRed:
        if names.a:
            fighters_in_red.append(names.a.text.strip().replace('\n',' '))
    return(fighters_in_red)


def get_fighters_in_blue(soup,class_name):
    fighters_in_blue =[]
    namesBlue = soup.find_all('div',class_=f'{class_name}')
    for names in namesBlue:
        if names.a:
            fighters_in_blue.append(names.a.text.strip().replace('\n',' '))
    return(fighters_in_blue)

def get_red_fighter_pics(soup,class_name):
    red_fighter_pics =[]
    fighter_pics_red = soup.find_all('div',class_=f'{class_name}')
    for pics in fighter_pics_red:
        if pics.img:
            #HOW TO only get the image src 
            red_fighter_pics.append(pics.img['src'])
    return(red_fighter_pics)

def get_blue_fighter_pics(soup,class_name):
    blue_fighter_pics = []
    fighter_pics_blue = soup.find_all('div',class_=class_name)
    for pics in fighter_pics_blue:
        if pics.img:
            blue_fighter_pics.append(pics.img['src'])
    return(blue_fighter_pics)
