import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QLabel


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 150)
        self.setWindowTitle('Вычисление выражений')

        self.input_field = QLineEdit(self)
        self.input_field.setPlaceholderText("Введите выражение")
        self.input_field.move(20, 30)
        self.input_field.resize(360, 30)

        self.calc_button = QPushButton('Вычислить', self)
        self.calc_button.move(150, 70)
        self.calc_button.resize(100, 30)
        self.calc_button.clicked.connect(self.calculate)

        self.result_field = QLineEdit(self)
        self.result_field.setPlaceholderText("Результат")
        self.result_field.move(20, 110)
        self.result_field.resize(360, 30)
        self.result_field.setReadOnly(True)  # чтобы пользователь не мог редактировать результат

    def calculate(self):
        expression = self.input_field.text()
        try:
            # Используем eval() для вычисления выражения
            result = eval(expression)
            self.result_field.setText(str(result))
        except Exception as e:
            self.result_field.setText("Ошибка!")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
