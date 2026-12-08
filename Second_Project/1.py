
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QLineEdit, QPushButton, QVBoxLayout,
    QMessageBox
)


class EvenNumbersApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Juft sonlarni chiqarish")
        self.setGeometry(500, 200, 400, 250)

        self.input = QLineEdit()
        self.input.setPlaceholderText(
            "Sonlarni probel bilan kiriting..."
        )

        self.button = QPushButton("Juft sonlarni chiqarish")
        self.result = QLabel("Natija shu yerda chiqadi")

        layout = QVBoxLayout()
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

        self.button.clicked.connect(self.find_even)

    def find_even(self):
        try:
            numbers = list(map(int, self.input.text().split()))

            if not numbers:
                raise ValueError

            even_numbers = [
                number for number in numbers
                if number % 2 == 0
            ]

            if even_numbers:
                self.result.setText(
                    " ".join(map(str, even_numbers))
                )
            else:
                self.result.setText("Juft son topilmadi!")

        except ValueError:
            QMessageBox.warning(
                self, "Xatolik",
                "Faqat butun sonlarni kiriting!"
            )


app = QApplication(sys.argv)
window = EvenNumbersApp()
window.show()
sys.exit(app.exec_())
