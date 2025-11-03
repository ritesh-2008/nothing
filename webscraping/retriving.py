import requests
from bs4 import BeautifulSoup
url="https://www.flipkart.com/search?q=football&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off"
r=requests.get(url)
soup=BeautifulSoup(r.content,"html.parser")
div=soup.find_all'div').text
print(div)

