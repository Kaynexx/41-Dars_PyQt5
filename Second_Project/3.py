
import sys
import ast
import math
import operator

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLineEdit,
    QPushButton, QGridLayout, QVBoxLayout,
    QLabel, QHBoxLayout
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


# =========================
# SAFE CALCULATOR ENGINE
# =========================

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_calculate(expression):
    tree = ast.parse(expression, mode="eval")

    def calculate(node):
        if isinstance(node, ast.Expression):
            return calculate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Invalid number")
            return node.value

        if isinstance(node, ast.BinOp):
            op = OPERATORS.get(type(node.op))

            if op is None:
                raise ValueError("Invalid operator")

            left = calculate(node.left)
            right = calculate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 10:
                raise ValueError("Power is too large")

            result = op(left, right)

            if not math.isfinite(result):
                raise ValueError("Invalid result")

            return result

        if isinstance(node, ast.UnaryOp):
            op = OPERATORS.get(type(node.op))

            if op is None:
                raise ValueError("Invalid operator")

            return op(calculate(node.operand))

        raise ValueError("Invalid expression")

    return calculate(tree)


# =========================
# MAIN WINDOW
# =========================

class Calculator(QWidget):

    def __init__(self):
        super().__init__()

        self.expression = ""
        self.just_calculated = False

        self.setup_ui()
        self.create_buttons()
        self.apply_style()

    # =====================
    # WINDOW DESIGN
    # =====================

    def setup_ui(self):
        self.setWindowTitle("NEX Calculator")
        self.setFixedSize(390, 590)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(22, 22, 22, 22)
        main_layout.setSpacing(15)

        header = QHBoxLayout()

        title = QLabel("NEX")
        title.setObjectName("title")

        subtitle = QLabel("CALCULATOR")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        header.addWidget(title)
        header.addWidget(subtitle)

        main_layout.addLayout(header)

        self.history = QLabel("Ready to calculate")
        self.history.setObjectName("history")
        self.history.setAlignment(Qt.AlignRight)

        main_layout.addWidget(self.history)

        self.display = QLineEdit()
        self.display.setObjectName("display")
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setText("0")
        self.display.setMinimumHeight(90)

        main_layout.addWidget(self.display)

        self.grid = QGridLayout()
        self.grid.setSpacing(10)

        main_layout.addLayout(self.grid)

        footer = QLabel("NEX CALCULATOR  •  PYQT5")
        footer.setObjectName("footer")
        footer.setAlignment(Qt.AlignCenter)

        main_layout.addWidget(footer)

        self.setLayout(main_layout)

    # =====================
    # BUTTONS
    # =====================

    def create_buttons(self):

        buttons = [
            ("AC", 0, 0, "special"),
            ("DEL", 0, 1, "special"),
            ("(", 0, 2, "special"),
            (")", 0, 3, "special"),

            ("7", 1, 0, "number"),
            ("8", 1, 1, "number"),
            ("9", 1, 2, "number"),
            ("/", 1, 3, "operator"),

            ("4", 2, 0, "number"),
            ("5", 2, 1, "number"),
            ("6", 2, 2, "number"),
            ("*", 2, 3, "operator"),

            ("1", 3, 0, "number"),
            ("2", 3, 1, "number"),
            ("3", 3, 2, "number"),
            ("-", 3, 3, "operator"),

            ("0", 4, 0, "number"),
            (".", 4, 1, "number"),
            ("%", 4, 2, "operator"),
            ("+", 4, 3, "operator"),

            ("x²", 5, 0, "special"),
            ("√", 5, 1, "special"),
            ("=", 5, 2, "equal"),
        ]

        for text, row, col, kind in buttons:

            button = QPushButton(text)
            button.setObjectName(kind)
            button.setMinimumHeight(58)
            button.setCursor(Qt.PointingHandCursor)

            button.clicked.connect(
                lambda checked=False, value=text:
                self.button_clicked(value)
            )

            if text == "=":
                self.grid.addWidget(button, row, col, 1, 2)
            else:
                self.grid.addWidget(button, row, col)

    # =====================
    # BUTTON ACTIONS
    # =====================

    def button_clicked(self, value):

        if value == "AC":
            self.clear()
            return

        if value == "DEL":
            self.delete_last()
            return

        if value == "=":
            self.calculate()
            return

        if value == "x²":
            if self.expression:
                self.expression = f"({self.expression})**2"
                self.update_display()
            return

        if value == "√":
            if self.expression:
                self.expression = f"({self.expression})**0.5"
                self.update_display()
            return

        if self.just_calculated:
            if value in "+-*/%":
                self.just_calculated = False
            else:
                self.expression = ""
                self.just_calculated = False

        if value == ".":
            self.add_decimal()
            return

        if value in "+-*/%":
            if not self.expression:
                if value != "-":
                    return

            elif self.expression[-1] in "+-*/%":
                self.expression = self.expression[:-1]

        self.expression += value
        self.update_display()

    # =====================
    # DECIMAL CONTROL
    # =====================

    def add_decimal(self):

        current_number = ""

        for char in reversed(self.expression):
            if char in "+-*/%()":
                break
            current_number = char + current_number

        if "." not in current_number:
            if not current_number:
                self.expression += "0"

            self.expression += "."
            self.update_display()

    # =====================
    # CALCULATE
    # =====================

    def calculate(self):

        if not self.expression:
            return

        try:
            result = safe_calculate(self.expression)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            old_expression = self.expression

            self.history.setText(old_expression + " =")

            self.expression = str(result)
            self.just_calculated = True

            self.display.setText(str(result))

        except ZeroDivisionError:
            self.display.setText("Cannot divide by zero")
            self.expression = ""
            self.just_calculated = True

        except Exception:
            self.display.setText("Invalid expression")
            self.expression = ""
            self.just_calculated = True

    # =====================
    # CLEAR / DELETE
    # =====================

    def clear(self):
        self.expression = ""
        self.just_calculated = False
        self.history.setText("Ready to calculate")
        self.display.setText("0")

    def delete_last(self):
        if self.just_calculated:
            self.clear()
            return

        self.expression = self.expression[:-1]
        self.update_display()

    # =====================
    # DISPLAY
    # =====================

    def update_display(self):
        self.display.setText(
            self.expression if self.expression else "0"
        )

    # =====================
    # KEYBOARD SUPPORT
    # =====================

    def keyPressEvent(self, event):

        key = event.key()

        if key == Qt.Key_Return or key == Qt.Key_Enter:
            self.calculate()

        elif key == Qt.Key_Backspace:
            self.delete_last()

        elif key == Qt.Key_Escape:
            self.clear()

        else:
            char = event.text()

            if char in "0123456789.+-*/%()":
                self.button_clicked(char)

    # =====================
    # PROFESSIONAL STYLE
    # =====================

    def apply_style(self):

        self.setStyleSheet("""
            QWidget {
                background-color: #10131A;
                color: #F5F7FA;
                font-family: Segoe UI;
            }

            QLabel#title {
                color: #63E6BE;
                font-size: 25px;
                font-weight: 800;
            }

            QLabel#subtitle {
                color: #687386;
                font-size: 10px;
                font-weight: bold;
                letter-spacing: 2px;
            }

            QLabel#history {
                color: #687386;
                font-size: 12px;
                padding-right: 5px;
            }

            QLineEdit#display {
                background-color: #191F2B;
                border: 1px solid #293243;
                border-radius: 16px;
                color: #FFFFFF;
                font-size: 32px;
                font-weight: bold;
                padding: 15px;
            }

            QPushButton {
                border: none;
                border-radius: 13px;
                font-size: 18px;
                font-weight: 600;
            }

            QPushButton#number {
                background-color: #202735;
                color: #F5F7FA;
            }

            QPushButton#number:hover {
                background-color: #303B4D;
            }

            QPushButton#operator {
                background-color: #263A45;
                color: #63E6BE;
            }

            QPushButton#operator:hover {
                background-color: #34515D;
            }

            QPushButton#special {
                background-color: #303746;
                color: #AAB5C5;
                font-size: 15px;
            }

            QPushButton#special:hover {
                background-color: #414C60;
            }

            QPushButton#equal {
                background-color: #63E6BE;
                color: #10131A;
                font-size: 24px;
            }

            QPushButton#equal:hover {
                background-color: #8AF0D0;
            }

            QLabel#footer {
                color: #515D70;
                font-size: 10px;
                letter-spacing: 2px;
                padding-top: 5px;
            }
        """)


# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    app.setStyle("Fusion")

    window = Calculator()
    window.show()

    sys.exit(app.exec_())
