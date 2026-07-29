import sys
import requests
from datetime import datetime, timedelta

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QComboBox,
)

from PySide6.QtCore import Qt, QTimer

API_KEY = "YOUR_API_KEY"

HEADERS = {
    "x-apisports-key": API_KEY
}


class FootballWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Football Live")
        self.resize(1000,700)

        layout=QVBoxLayout()

        title=QLabel("⚽ مسابقات امروز و فردا")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:28px;font-weight:bold;color:green;")
        layout.addWidget(title)

        self.search=QLineEdit()
        self.search.setPlaceholderText("جستجوی تیم ...")
        self.search.textChanged.connect(self.refresh)
        layout.addWidget(self.search)

        self.combo=QComboBox()
        self.combo.addItem("همه لیگ ها")
        self.combo.currentIndexChanged.connect(self.refresh)
        layout.addWidget(self.combo)

        self.table=QTableWidget()

        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "تاریخ",
            "ساعت",
            "لیگ",
            "میزبان",
            "میهمان",
            "وضعیت"
        ])

        layout.addWidget(self.table)

        btn=QPushButton("بروزرسانی")

        btn.clicked.connect(self.refresh)

        layout.addWidget(btn)

        self.setLayout(layout)

        self.timer=QTimer()

        self.timer.timeout.connect(self.refresh)

        self.timer.start(30000)

        self.refresh()

    def get_matches(self,date):

        url=f"https://v3.football.api-sports.io/fixtures?date={date}"

        r=requests.get(url,headers=HEADERS)

        data=r.json()

        games=[]

        for item in data.get("response",[]):

            games.append({

                "date":date,

                "league":item["league"]["name"],

                "home":item["teams"]["home"]["name"],

                "away":item["teams"]["away"]["name"],

                "status":item["fixture"]["status"]["short"],

                "time":item["fixture"]["date"][11:16]

            })

        return games

    def refresh(self):

        today=datetime.now().strftime("%Y-%m-%d")

        tomorrow=(datetime.now()+timedelta(days=1)).strftime("%Y-%m-%d")

        games=self.get_matches(today)+self.get_matches(tomorrow)

        leagues=set()

        for g in games:
            leagues.add(g["league"])

        if self.combo.count()==1:
            for l in sorted(leagues):
                self.combo.addItem(l)

        text=self.search.text().lower()

        league=self.combo.currentText()

        rows=[]

        for g in games:

            if text:

                if text not in g["home"].lower() and text not in g["away"].lower():
                    continue

            if league!="همه لیگ ها":

                if g["league"]!=league:
                    continue

            rows.append(g)

        self.table.setRowCount(len(rows))

        for r,g in enumerate(rows):

            self.table.setItem(r,0,QTableWidgetItem(g["date"]))
            self.table.setItem(r,1,QTableWidgetItem(g["time"]))
            self.table.setItem(r,2,QTableWidgetItem(g["league"]))
            self.table.setItem(r,3,QTableWidgetItem(g["home"]))
            self.table.setItem(r,4,QTableWidgetItem(g["away"]))
            self.table.setItem(r,5,QTableWidgetItem(g["status"]))


app=QApplication(sys.argv)

window=FootballWindow()

window.show()

sys.exit(app.exec())





