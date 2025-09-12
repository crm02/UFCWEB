from bs4 import BeautifulSoup
import requests

#with open('C:/Users/incur/Documents/my_website/my_website/homepage.html') as f:
#    soup = BeautifulSoup(f,'lxml')
#
#print(soup.prettify())

#match = soup.title.text
#print(match)

#match2 = soup.find('div', class_ ='categories').text
#print(match2)

# HOW TO USE ON ACTUALLY WEBSITE

source = requests.get('https://www.ufc.com/event/ufc-fight-night-september-13-2025').text
soup2 = BeautifulSoup(source, 'lxml')
#print(soup2.prettify()) 

#ranks = soup2.find('div',class_='c-listing-fight__ranks-row').text
#print(ranks)

#fighter_names = soup2.find('div',class_ ='c-listing-fight__names-row').text
#print(fighter_names)

# Main event card info
#main_event = soup2.find('li',class_='l-listing__item')
#print(main_event)

#Prints Lopez, and then his ranking
fighter_red = soup2.find('div',class_='c-listing-fight__corner-name c-listing-fight__corner-name--red').text
fighter_red_ranking = soup2.find('div', class_='js-listing-fight__corner-rank c-listing-fight__corner-rank').text
#print(fighter_red, fighter_red_ranking )


# FOR PROJECT, FIND FIGHTERS IN RED AND BLUE CORNERS, THEIR RANK, and PHOTOS, GROUP THEM IN LISTS SEPARATELY

#fighters_in_red = []
#namesRed =soup2.find_all('div',class_='c-listing-fight__corner-name c-listing-fight__corner-name--red')

#rank = []
#ranks = soup2.find_all('div',class_='js-listing-fight__corner-rank c-listing-fight__corner-rank')
#for numbers in ranks:
#    if numbers.span:
#        rank.append(numbers.span.text)
#print(rank)

#for names in namesRed:
#    if names.a:
#        fighters_in_red.append(names.a.text.strip().replace('\n',' '))
#print(fighters_in_red)

def get_fighters_in_red(soup,class_name):
    fighters_in_red =[]
    namesRed = soup.find_all('div', class_=f'{class_name}')
    for names in namesRed:
        if names.a:
            fighters_in_red.append(names.a.text.strip().replace('\n',' '))
    return(fighters_in_red)




#fighters_in_blue =[]
#namesBlue = soup2.find_all('div',class_='c-listing-fight__corner-name c-listing-fight__corner-name--blue')
#for names in namesBlue:
#    if names.a:
#        fighters_in_blue.append(names.a.text.strip().replace('\n',' '))
#print(fighters_in_blue)


def get_fighters_in_blue(soup,class_name):
    fighters_in_blue =[]
    namesBlue = soup.find_all('div',class_=f'{class_name}')
    for names in namesBlue:
        if names.a:
            fighters_in_blue.append(names.a.text.strip().replace('\n',' '))
    return(fighters_in_blue)





#red_fighter_pics = []
#fighter_pics_red = soup2.find_all('div',class_='c-listing-fight__corner-image--red')
#for pics in fighter_pics_red:
#    if pics.img:
#        #HOW TO only get the image src 
#        red_fighter_pics.append(pics.img['src'])
#print(red_fighter_pics)

def get_red_fighter_pics(soup,class_name):
    red_fighter_pics =[]
    fighter_pics_red = soup.find_all('div',class_=f'{class_name}')
    for pics in fighter_pics_red:
        if pics.img:
            #HOW TO only get the image src 
            red_fighter_pics.append(pics.img['src'])
    return(red_fighter_pics)


####
#blue_fighter_pics = []
#fighter_pics_blue = soup2.find_all('div',class_='c-listing-fight__corner-image--blue')
#for pics in fighter_pics_blue:
#    if pics.img:
#        blue_fighter_pics.append(pics.img['src'])
#print(blue_fighter_pics)
        

def get_blue_fighter_pics(soup,class_name):
    blue_fighter_pics = []
    fighter_pics_blue = soup.find_all('div',class_=class_name)
    for pics in fighter_pics_blue:
        if pics.img:
            blue_fighter_pics.append(pics.img['src'])
    return(blue_fighter_pics)

#print(get_fighters_in_blue(soup2,'c-listing-fight__corner-name c-listing-fight__corner-name--blue'))

#print(ranks)

#for i in range(len(fighters_in_blue)):
#    fighters_in_red

event_name = soup2.find('div',class_='field field--name-node-title field--type-ds field--label-hidden field__item').text
print(event_name)

