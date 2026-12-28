import random
import requests

from bs4 import BeautifulSoup

def send_random_gif(info):
    """d"""
    message_str = info.message.content.replace(' ', '-')
    response = requests.get(f'https://tenor.com/search/{message_str}-gifs')

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all anchor tags and extract the 'href' attribute
    urls = [a['href'] for a in soup.find_all('a', href=True)]
    final_url = []
    # Print or save the URLs
    for url in urls:
        if url[:5] == '/view':
            final_url.append(url)

    info.return_message = f'https://tenor.com{random.choice(final_url)}'
