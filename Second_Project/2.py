
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QTextEdit, QPushButton, QVBoxLayout
)


class TextAnalyzer(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Matn tahlil dasturi")
        self.setGeometry(500, 200, 400, 400)

        self.input = QTextEdit()
        self.input.setPlaceholderText("Matn kiriting...")

        self.words_label = QLabel("So'zlar soni: 0")
        self.letters_label = QLabel("Harflar soni: 0")
        self.symbols_label = QLabel("Belgilar soni: 0")

        self.button = QPushButton("Hisobla")

        layout = QVBoxLayout()

        layout.addWidget(self.input)
        layout.addWidget(self.words_label)
        layout.addWidget(self.letters_label)
        layout.addWidget(self.symbols_label)
        layout.addWidget(self.button)

        self.setLayout(layout)

        self.button.clicked.connect(self.analyze_text)

    def analyze_text(self):
        text = self.input.toPlainText()

        words = len(text.split())

        letters = sum(
            1 for char in text
            if char.isalpha()
        )

        symbols = len(text)

        self.words_label.setText(
            f"So'zlar soni: {words}"
        )

        self.letters_label.setText(
            f"Harflar soni: {letters}"
        )

        self.symbols_label.setText(
            f"Belgilar soni: {symbols}"
        )


app = QApplication(sys.argv)
window = TextAnalyzer()
window.show()
sys.exit(app.exec_())
