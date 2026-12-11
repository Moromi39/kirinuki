import signal
import sys
from pathlib import Path
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication, QLineEdit, QMainWindow, QVBoxLayout, QWidget, QHBoxLayout, QPushButton
)
from tentoku import Token
from ocr_handling import handle_ocr
from html_lookup import raw_lookup
from tokenize_phrase import TokenizePhrase, DictionaryForm


signal.signal(signal.SIGINT, signal.SIG_DFL)


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.text = "Look up a word or use ocr for visual search..."
        self.setWindowTitle("Kirinuki")
        self.resize(900, 700)
        self.tokens: list[Token] = []
        self.token_map: dict[str, list[str]]= {}

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.sub_button = QPushButton("Submit")
        self.ocr_button = QPushButton("Ocr")
        self.search = QLineEdit()
        self.search.setPlaceholderText(self.text)
        
        hlayout = QHBoxLayout()
        hlayout.addWidget(self.search)
        hlayout.addWidget(self.sub_button)
        hlayout.addWidget(self.ocr_button)


        layout.addLayout(hlayout)

        self.lookup_result = QWebEngineView()
        self.html: str = ""
        # self.lookup_result.load(QUrl.fromLocalFile(str(html.resolve())))
        layout.addWidget(self.lookup_result, stretch=1)


        self.ocr_button.clicked.connect(self.run_ocr)

    def run_ocr(self):
        self.text = handle_ocr()
        self.tokens = TokenizePhrase(self.text)
        self.token_map = DictionaryForm(self.tokens)


        self.search.setPlaceholderText(self.text)
        self.html = next(iter(self.token_map.values()))[0] #"\n".join(raw_lookup(self.text)) #will deprecate once full tokenization
        self.lookup_result.setHtml(self.html, QUrl.fromLocalFile(str(Path(__file__).parent.resolve()) + "/dictionaries/jitendex/"))



if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())


