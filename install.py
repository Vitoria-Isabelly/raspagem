import requests, os, bs4

url = 'https://www.youtube.com/'
os.makedirs('youtube',exist_ok=True)
while not url.endswith('#'):
    print('Dowloading page %s...'% url)
res = requests.get(url)
res.raise_for_status()
soup = bs4.BeautifulSoup(res.text)
print(soup)
