import signal
import sys
from pathlib import Path
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication, QLineEdit, QMainWindow, QVBoxLayout, QWidget, QHBoxLayout, QPushButton
)

signal.signal(signal.SIGINT, signal.SIG_DFL)


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kirinuki")
        self.resize(900, 700)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.button = QPushButton("Submit")
        self.search = QLineEdit()
        self.search.setPlaceholderText("Look up a word or use ocr for visual search...")
        
        hlayout = QHBoxLayout()
        hlayout.addWidget(self.search)
        hlayout.addWidget(self.button)


        layout.addLayout(hlayout)

        self.lookup_result = QWebEngineView()
        html = Path(__file__).parent / "dictionaries/jitendex/test_html.html"
        self.lookup_result.load(QUrl.fromLocalFile(str(html.resolve())))
        layout.addWidget(self.lookup_result, stretch=1)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())


