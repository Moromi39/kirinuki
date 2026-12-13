import signal
import sys
from pathlib import Path
from PySide6.QtCore import QUrl, Qt
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication, QLineEdit, QMainWindow, QVBoxLayout, QWidget, QHBoxLayout, QPushButton, QGroupBox, QSizePolicy
)
from tentoku import Token
from ocr_handling import handle_ocr
from html_lookup import raw_lookup
from tokenize_phrase import TokenizePhrase, DictionaryForm


signal.signal(signal.SIGINT, signal.SIG_DFL)


class TextButton(QPushButton):
    
    def __init__(self, text="", parent=None, h_padding=1):
        super().__init__(text, parent)
        self._h_padding = h_padding
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.setFlat(True)
        

    def sizeHint(self):
        hint = super().sizeHint()
        text_w = self.fontMetrics().horizontalAdvance(self.text())
        hint.setWidth(text_w + self._h_padding * 2)
        return hint
    
    def minimumSizeHint(self):
        return self.sizeHint()

    def setText(self, text):
        super().setText(text)
        self.updateGeometry()

    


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


        # token_group = QGroupBox()
        self.token_layout = QHBoxLayout()
        self.token_layout.setSpacing(0)
        self.token_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
    
        

        layout.addLayout(hlayout)

        # layout.addWidget(token_group)

        layout.addLayout(self.create_text_buttons(self.tokens, self.token_layout))

        self.lookup_result = QWebEngineView()
        self.html: str = ""
        # self.lookup_result.load(QUrl.fromLocalFile(str(html.resolve())))
        layout.addWidget(self.lookup_result, stretch=1)


        self.ocr_button.clicked.connect(self.run_ocr)
        self.sub_button.clicked.connect(self.on_submit)
        


    def clear_Hlayout(self, layout: QHBoxLayout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def on_submit(self):
        self.text = self.search.text()
        self.tokens = TokenizePhrase(self.text)
        self.token_map = DictionaryForm(self.tokens)
        self.html = next(iter(self.token_map.values()))[0]
        self.create_text_buttons(self.tokens, self.token_layout)
        self.update_html(self.html)

    def update_html(self, html):
        self.search.setText(self.text)
        self.lookup_result.setHtml(html, QUrl.fromLocalFile(str(Path(__file__).parent.resolve()) + "/dictionaries/jitendex/"))


    def run_ocr(self):
        self.text = handle_ocr()
        self.tokens = TokenizePhrase(self.text)
        self.token_map = DictionaryForm(self.tokens)

        self.html = next(iter(self.token_map.values()))[0] #"\n".join(raw_lookup(self.text)) #will deprecate once full tokenization

        self.create_text_buttons(self.tokens, self.token_layout)
        self.update_html(self.html)


    def create_text_buttons(self, tokens, layout):
        self.clear_Hlayout(layout)
        for token in tokens:
            button = TextButton(token.text)
            button.clicked.connect(lambda checked=False, t=token: self.update_html(self.token_map[t.text][0]))
            layout.addWidget(button)
        return layout


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())


