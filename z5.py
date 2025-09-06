import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QCheckBox, QSpinBox, QPushButton, QPlainTextEdit
)
from PyQt6.QtCore import Qt


class RestaurantOrder(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Заказ в ресторане")
        self.setGeometry(300, 300, 500, 400)
        self.menu = {
            "Салат Цезарь": 350,
            "Суп Том Ям": 400,
            "Паста Карбонара": 450,
            "Стейк Рибай": 1200,
            "Десерт Тирамису": 300
        }
        self.initUI()

    def initUI(self):
        main_layout = QVBoxLayout()

        main_layout.addWidget(QLabel("Выберите блюда и укажите количество:"))

        # Контейнер для блюд
        self.dishes_layout = QVBoxLayout()

        # Для каждого блюда создаем чекбокс и спинбокс для количества
        self.dish_widgets = {}  # ключ: название блюда, значение: (checkbox, spinbox)
        for dish, price in self.menu.items():
            h_layout = QHBoxLayout()

            checkbox = QCheckBox(f"{dish} - {price} руб.")
            spinbox = QSpinBox()
            spinbox.setRange(1, 20)
            spinbox.setValue(1)
            spinbox.setEnabled(False)  # по умолчанию неактивен, пока не выбран чекбокс

            # При выборе чекбокса включаем спинбокс и ставим количество 1
            checkbox.stateChanged.connect(lambda state, sb=spinbox: self.on_checkbox_changed(state, sb))

            h_layout.addWidget(checkbox)
            h_layout.addWidget(QLabel("Количество:"))
            h_layout.addWidget(spinbox)
            h_layout.addStretch()

            self.dishes_layout.addLayout(h_layout)
            self.dish_widgets[dish] = (checkbox, spinbox)

        main_layout.addLayout(self.dishes_layout)

        # Кнопка для оформления заказа
        self.order_btn = QPushButton("Оформить заказ")
        self.order_btn.clicked.connect(self.make_order)
        main_layout.addWidget(self.order_btn)

        # Поле для вывода чека
        self.check_output = QPlainTextEdit()
        self.check_output.setReadOnly(True)
        main_layout.addWidget(self.check_output)

        self.setLayout(main_layout)

    def on_checkbox_changed(self, state, spinbox):
        if state == Qt.CheckState.Checked.value:
            spinbox.setEnabled(True)
            spinbox.setValue(1)
        else:
            spinbox.setEnabled(False)
            spinbox.setValue(1)

    def make_order(self):
        order_lines = []
        total = 0
        for dish, (checkbox, spinbox) in self.dish_widgets.items():
            if checkbox.isChecked():
                qty = spinbox.value()
                price = self.menu[dish]
                cost = price * qty
                total += cost
                order_lines.append(f"{dish}: {qty} x {price} = {cost} руб.")

        if not order_lines:
            self.check_output.setPlainText("Вы не выбрали ни одного блюда.")
            return

        order_lines.append("\nИтого: {} руб.".format(total))
        self.check_output.setPlainText("\n".join(order_lines))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RestaurantOrder()
    window.show()
    sys.exit(app.exec())
