url1 ='https://www.google.com/finance/quote/INFY:NSE'
url2 ='https://www.google.com/finance/quote/INFY:BSE'

import requests #this will make requests on the web pages  
from bs4 import BeautifulSoup  # this will extrcat data like prices , day , quantity
import time #usally time 


ticker='INFY'
url  = f'https://www.google.com/finance/quote/{ticker}:NSE'
for i in range(10000000)
  response = requests.get(url)
  soup = BeautifulSoup(response.text,'html.parser')
  class1 = "YMlKec fxKbKc"
  price = float(soup.find(class_=class1).text.strip()[1:].replace(",",""))
  print(price)
  time.sleep(2)
