import os
from urllib.parse import urlparse, parse_qs, unquote, urljoin
from bs4 import BeautifulSoup
import requests
from subjects import subject_codes

while True:
    try:
        subject_code = (input("Please enter the subject code of the subject you want: "))
        if len(subject_code) == 4:
            print(f"That would be {subject_codes[(subject_code)]}")
            Year = input("From which year? ")
            break
        else:
            print("Invalid Subject code or Year")
        
    except (ValueError,KeyError):
        print("Invalid Subject Code")
subject = subject_codes[subject_code].lower().replace(" ", "-")
url = f"https://pastpapers.papacambridge.com/papers/caie/igcse-{subject}-{subject_code}-{Year}-may-june"

response = requests.get(url)
print("Requested:", url)
print("Received:", response.url)
print("Status:", response.status_code)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text,"html.parser")
links = soup.select(".badge.badge-info")
for i in links:
    folder = subject_codes[subject_code]
    if not os.path.exists(folder):
        os.makedirs(folder)
    durl = urljoin("https://pastpapers.papacambridge.com/", i["href"])
    print(durl)
    response = requests.get(durl)
    pdf_url = parse_qs(urlparse(durl).query)["files"][0]
    filename = unquote(pdf_url.split("/")[-1])
    with open(os.path.join(folder, filename), "wb") as f:
        f.write(response.content)
