import requests
import pandas as pd
from bs4 import BeautifulSoup


def question_9():
    url = "https://en.wikipedia.org/wiki/Machine_learning"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    content = soup.find('div', id='mw-content-text')

    target_table = None
    for table in content.find_all('table'):
        if len(table.find_all('tr')) >= 3:
            target_table = table
            break

    if target_table:
        rows = target_table.find_all('tr')
        headers_list = [th.get_text().strip() for th in rows[0].find_all('th')]

        data = []
        for tr in rows[1:]:
            cols = [td.get_text().strip() for td in tr.find_all('td')]
            if cols:
                if headers_list and len(cols) < len(headers_list):
                    cols += [""] * (len(headers_list) - len(cols))
                data.append(cols)

        df = pd.DataFrame(data, columns=headers_list if headers_list else [f"col{i + 1}" for i in range(len(data[0]))])
        df.to_csv('wiki_table.csv', index=False)
        print("Table saved to wiki_table.csv")


question_9()