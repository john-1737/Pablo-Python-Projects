import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLCDNumber
from PyQt6.QtCore import QAbstractTableModel, Qt
from PyQt6.QtGui import QAction, QIcon
from tkinter import filedialog
from csv import reader, writer

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.w = None
        self.setWindowTitle('LCD Display')
        lcd = QLCDNumber()
        lcd.display(-3.3)
        self.setCentralWidget(lcd)

app = QApplication(sys.argv)
window = Window()
window.show()

app.exec()