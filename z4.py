import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit

MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..'
}


class MorseApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Азбука Морзе')
        self.setGeometry(300, 300, 600, 200)

        self.line_edit = QLineEdit(self)
        self.line_edit.setPlaceholderText("Нажмите кнопку с буквой, чтобы добавить код Морзе")
        self.line_edit.setGeometry(20, 20, 560, 40)

        # Создаем кнопки с буквами A-Z в цикле
        btn_width = 40
        btn_height = 40
        margin = 5
        letters = list(MORSE_CODE.keys())

        # Расположим кнопки в несколько рядов (например, по 13 кнопок в ряд)
        buttons_per_row = 13
        for i, letter in enumerate(letters):
            btn = QPushButton(letter, self)
            row = i // buttons_per_row
            col = i % buttons_per_row
            x = 20 + col * (btn_width + margin)
            y = 80 + row * (btn_height + margin)
            btn.setGeometry(x, y, btn_width, btn_height)
            btn.clicked.connect(self.make_button_handler(letter))

    def make_button_handler(self, letter):
        # Возвращает функцию-обработчик для кнопки с буквой letter
        def handler():
            code = MORSE_CODE[letter]
            current_text = self.line_edit.text()
            # Добавляем код Морзе с пробелом для разделения
            if current_text and not current_text.endswith(' '):
                current_text += ' '
            self.line_edit.setText(current_text + code)

        return handler


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MorseApp()
    window.show()
    sys.exit(app.exec())
