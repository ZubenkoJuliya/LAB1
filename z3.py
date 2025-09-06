import sys
from PyQt6.QtWidgets import QApplication, QWidget, QCheckBox, QLabel, QVBoxLayout, QHBoxLayout


class Example(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 400, 200)
        self.setWindowTitle('Чекбоксы и скрытие/показ виджетов')

        main_layout = QVBoxLayout()

        self.label1 = QLabel("Это первый виджет", self)
        self.label2 = QLabel("Это второй виджет", self)
        self.label3 = QLabel("Это третий виджет", self)

        self.checkbox1 = QCheckBox("Показать первый", self)
        self.checkbox2 = QCheckBox("Показать второй", self)
        self.checkbox3 = QCheckBox("Показать третий", self)

        self.checkbox1.setChecked(True)
        self.checkbox2.setChecked(True)
        self.checkbox3.setChecked(True)

        self.checkbox1.stateChanged.connect(self.toggle_widgets)
        self.checkbox2.stateChanged.connect(self.toggle_widgets)
        self.checkbox3.stateChanged.connect(self.toggle_widgets)

        layout1 = QHBoxLayout()
        layout1.addWidget(self.checkbox1)
        layout1.addWidget(self.label1)

        layout2 = QHBoxLayout()
        layout2.addWidget(self.checkbox2)
        layout2.addWidget(self.label2)

        layout3 = QHBoxLayout()
        layout3.addWidget(self.checkbox3)
        layout3.addWidget(self.label3)

        main_layout.addLayout(layout1)
        main_layout.addLayout(layout2)
        main_layout.addLayout(layout3)

        self.setLayout(main_layout)

    def toggle_widgets(self):
        # Универсальный обработчик, который показывает или скрывает виджеты
        sender = self.sender()
        if sender == self.checkbox1:
            self.label1.setVisible(sender.isChecked())
        elif sender == self.checkbox2:
            self.label2.setVisible(sender.isChecked())
        elif sender == self.checkbox3:
            self.label3.setVisible(sender.isChecked())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())
