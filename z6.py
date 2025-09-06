import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QMessageBox
)
from PyQt6.QtCore import Qt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор")
        self.setFixedSize(300, 400)
        self.initUI()
        self.expression = ""  # Хранит текущее выражение

    def initUI(self):
        layout = QVBoxLayout()

        # Поле для отображения выражения и результата
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFixedHeight(40)
        self.display.setStyleSheet("font-size: 20px;")
        layout.addWidget(self.display)

        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['+/-', '0', '.', '+'],
            ['C', '=']
        ]

        for row in buttons:
            row_layout = QHBoxLayout()
            for btn_text in row:
                btn = QPushButton(btn_text)
                btn.setFixedHeight(40)
                btn.setStyleSheet("font-size: 18px;")
                btn.clicked.connect(self.on_button_clicked)
                row_layout.addWidget(btn)
            layout.addLayout(row_layout)

        self.setLayout(layout)

    def on_button_clicked(self):
        sender = self.sender()
        text = sender.text()

        if text == 'C':
            # Очистить выражение
            self.expression = ""
            self.display.setText(self.expression)
        elif text == '=':
            # Вычислить выражение
            self.calculate()
        elif text == '+/-':
            # Изменить знак текущего числа
            self.toggle_sign()
        else:
            # Добавить символ к выражению
            self.expression += text
            self.display.setText(self.expression)

    def toggle_sign(self):
        # Попытка изменить знак последнего числа в выражении
        import re
        # Найдём последнее число в выражении
        pattern = r'(-?\d*\.?\d*)$'
        match = re.search(pattern, self.expression)
        if match:
            number = match.group(1)
            if number.startswith('-'):
                new_number = number[1:]
            else:
                new_number = '-' + number
            self.expression = self.expression[:match.start(1)] + new_number
            self.display.setText(self.expression)
        else:
            # Если число не найдено, добавим минус в начало
            self.expression = '-' + self.expression
            self.display.setText(self.expression)

    def calculate(self):
        try:
            # Безопасное вычисление выражения
            # Разрешаем только цифры, точки и операции + - * /
            allowed_chars = "0123456789+-*/.() "
            if any(c not in allowed_chars for c in self.expression):
                raise ValueError("Недопустимые символы в выражении")

            # Вычисляем результат
            result = eval(self.expression)

            # Проверка деления на ноль (если результат бесконечность)
            if result == float('inf') or result == float('-inf'):
                raise ZeroDivisionError

            self.display.setText(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            QMessageBox.critical(self, "Ошибка", "Деление на ноль невозможно!")
            self.expression = ""
            self.display.setText(self.expression)
        except Exception:
            QMessageBox.warning(self, "Ошибка", "Некорректное выражение")
            self.expression = ""
            self.display.setText(self.expression)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec())
