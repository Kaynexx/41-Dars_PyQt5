
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QPushButton, QVBoxLayout,
    QMessageBox
)


class SquareApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kvadrat chizish")
        self.setGeometry(500, 200, 350, 350)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Son kiriting...")

        self.button = QPushButton("Chizish")
        self.result = QLabel("")

        self.result.setStyleSheet("""
            font-size: 16px;
            font-family: Consolas;
        """)

        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

        self.button.clicked.connect(self.draw_square)

    def draw_square(self):
        try:
            n = int(self.input.text())

            if n <= 0 or n > 30:
                raise ValueError

            square = "\n".join(
                " ".join(["*"] * n)
                for _ in range(n)
            )

            self.result.setText(square)

        except ValueError:
            QMessageBox.warning(
                self, "Xatolik",
                "1 dan 30 gacha butun son kiriting!"
            )


app = QApplication(sys.argv)
window = SquareApp()
window.show()
sys.exit(app.exec_())
