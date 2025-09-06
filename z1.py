import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QLabel


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 150)
        self.setWindowTitle('Перекидыватель слов')

        self.line_edit1 = QLineEdit(self)
        self.line_edit1.setPlaceholderText("Введите текст сюда")
        self.line_edit1.move(20, 50)
        self.line_edit1.resize(150, 30)

        self.line_edit2 = QLineEdit(self)
        self.line_edit2.setPlaceholderText("Текст будет здесь")
        self.line_edit2.move(230, 50)
        self.line_edit2.resize(150, 30)

        self.btn = QPushButton('->', self)
        self.btn.resize(50, 30)
        self.btn.move(175, 50)

        # Переменная для отслеживания направления
        self.direction = True  # True: из 1 в 2, False: из 2 в 1

        # Подключение обработчика
        self.btn.clicked.connect(self.toggle_text)

    def toggle_text(self):
        if self.direction:
            # Переносим текст из первого поля во второе
            text = self.line_edit1.text()
            self.line_edit2.setText(text)
            # Очищаем первое поле
            self.line_edit1.clear()
            # Меняем стрелку
            self.btn.setText('<-')
        else:
            # Переносим текст из второго поля в первое
            text = self.line_edit2.text()
            self.line_edit1.setText(text)
            # Очищаем второе поле
            self.line_edit2.clear()
            # Меняем стрелку
            self.btn.setText('->')
        # Переключаем направление
        self.direction = not self.direction


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
