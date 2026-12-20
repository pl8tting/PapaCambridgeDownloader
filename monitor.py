
import json
from PySide6 import QtWidgets as q
from PySide6.QtCore import QTimer
def update_progress():
    with open("progress.json", "r") as f:
        data = json.load(f)
    num = int((data["files_done"]/final) * 100)
    progress_Bar.setValue(num)
    
app = q.QApplication([])
window = q.QWidget()
window.setWindowTitle("Progress")
layout = q.QVBoxLayout()
progress_Bar = q.QProgressBar()
with open("progress.json", "r") as f:
    data = json.load(f)
final = data["number"]
layout.addWidget(progress_Bar)
window.setLayout(layout)
window.show()
timer = QTimer()
timer.timeout.connect(update_progress)
timer.start(500)
app.exec()


