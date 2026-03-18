from pypdf import PdfReader
import os
import re

path = 'input'
files = os.listdir(path)

# ex: 29/12/2024 SHOP NAME WHYNOT BE 13,97
keep_line_regex = r'(\d{2}/\d{2}/\d{4})(.*)(\d+\,*\d+)'

moves = []
for file in files:
    print(f'Converting file: {file}')
    reader = PdfReader(f'{path}/{file}')

    for page in reader.pages:
        lines = page.extract_text().splitlines()

        for line in lines:
            match = re.match(keep_line_regex, line)
            if match:
                d = match.group(1)
                text = match.group(2).strip()
                amount = float(match.group(3).replace(',','.'))
                print(f'date: [{d}], text: [{text}], amount: [{amount}]')
                moves.append(text)
