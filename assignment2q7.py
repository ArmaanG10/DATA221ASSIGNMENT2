import requests
from bs4 import BeautifulSoup


def question_7():
    url = "https://en.wikipedia.org/wiki/Data_science"
    # Added headers to mimic a real browser request
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')

        if soup.title:
            print(soup.title.string)

        content_div = soup.find('div', id='mw-content-text')
        if content_div:
            paragraphs = content_div.find_all('p')
            for p in paragraphs:
                text = p.get_text().strip()
                if len(text) >= 50:
                    print(text)
                    break
    else:
        print(f"Failed to retrieve page. Status code: {response.status_code}")


question_7()