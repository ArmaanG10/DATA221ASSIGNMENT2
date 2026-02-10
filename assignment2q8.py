import requests
from bs4 import BeautifulSoup


def question_8():
    url = "https://en.wikipedia.org/wiki/Data_science"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    content_div = soup.find('div', id='mw-content-text')

    excluded = ["References", "External links", "See also", "Notes"]
    headings = []

    for h2 in content_div.find_all('h2'):
        title = h2.get_text().replace('[edit]', '').strip()
        if not any(ex in title for ex in excluded):
            headings.append(title)

    with open('headings.txt', 'w', encoding='utf-8') as f:
        for h in headings:
            f.write(h + "\n")

    for h in headings:
        print(h)


question_8()