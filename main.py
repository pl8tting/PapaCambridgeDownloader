import subprocess
import sys
import os
from urllib.parse import urlparse, parse_qs, unquote, urljoin
from bs4 import BeautifulSoup
import requests
from subjects import subject_codes
from PySide6 import QtWidgets as q
import json

can_continue = True

progress = {
    "number":0,
    "files_done":0,
    "status":"Downloading"
}

def verify(val,type):
    global can_continue
    while True:
        try:
            if len(val) == 4 and int(val) < 2027:
                if type == "y":
                    if int(val) < 2027:
                        can_continue = True
                        return True
                else:
                    if val[0] == "0" and int(val) < 1000:
                        can_continue = True
                        return True
                    else:
                        label3.setText("Status: Invalid Subject code or Year")
                        return False

            else:
                label3.setText("Status: Invalid Subject code or Year")
                return False
            
        except (ValueError,KeyError):
            label3.setText("Status: Invalid Subject code or Year")
            return False



def download():
    if can_continue == True:
        global label3
        subject = subject_codes[subject_code].lower().replace(" ", "-")
        url = f"https://pastpapers.papacambridge.com/papers/caie/igcse-{subject}-{subject_code}-{Year}-may-june"

        response = requests.get(url)
        print("Requested:", url)
        print("Received:", response.url)
        print("Status:", response.status_code)
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text,"html.parser")
        links = soup.select(".badge.badge-info")
        window.hide()
        progress["number"] = len(links)
        monitor = subprocess.Popen([sys.executable, "monitor.py"])
        for i in links:
            progress["files_done"] = links.index(i) + 1
            with open("progress.json", "w") as f:
                json.dump(progress, f)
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
        progress["status"]= "Done"
        window.show()
        monitor.terminate()



def read_input(inputbox):
    global subject_code
    subject_code = inputbox.text()
    if verify(subject_code,"s") == True:
        label3.setText(f"Status: Subject is {subject_codes[subject_code]}")

def read_input2(inputbox):
    global Year
    Year = inputbox.text()
    if verify(Year,"y") == True:
        label3.setText(f"Status: Year is {Year}")

subject_code = "0000"
Year = "0"

app = q.QApplication([])
window = q.QWidget()
window.setWindowTitle("PapaCambridge Past Papers")
layout = q.QHBoxLayout()
layout1 = q.QVBoxLayout()
label1 = q.QLabel("Subject Code of the papers you want? ")
inputbox1= q.QLineEdit()
button1 = q.QPushButton(" Enter ")
layout.addWidget(label1)
layout.addWidget(inputbox1)
layout.addWidget(button1)
window.setLayout(layout1)

label2 = q.QLabel("Year?                                      ")
inputbox2 = q.QLineEdit()
button2 = q.QPushButton(" Enter ")
layout2 = q.QHBoxLayout()
layout2.addWidget(label2)
layout2.addWidget(inputbox2)
layout2.addWidget(button2)

label3 = q.QLabel("Status: Waiting")
layout3 = q.QHBoxLayout()
layout3.addWidget(label3)

layout4 = q.QHBoxLayout()
button3 = q.QPushButton("Download")
button3.clicked.connect(download)
layout4.addWidget(button3)

layout1.addLayout(layout)
layout1.addLayout(layout2)
layout1.addLayout(layout3)
layout1.addLayout(layout4)


button1.clicked.connect(lambda: read_input(inputbox1))
button2.clicked.connect(lambda: read_input2(inputbox2))



window.show()
app.exec()

















    
