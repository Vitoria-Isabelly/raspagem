from bs4 import BeautifulSoup
import requests

url = 'https://g1.globo.com/'
respostas = requests.get(url)
conteudo_html = respostas.content

soup = BeautifulSoup(conteudo_html , 'html.parser')

links = soup.find_all('h2')

for link in links:
    print("textos: {%s}, URL: {%s}" % (link.text, link.get('href')))
