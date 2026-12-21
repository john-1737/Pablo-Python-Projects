import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel, QTextEdit, QTableView, QFileDialog, QMessageBox, QGridLayout, QWidget, QToolBar, QVBoxLayout
from PyQt6.QtCore import QAbstractTableModel, Qt
from PyQt6.QtGui import QAction, QIcon
from tkinter import filedialog
from csv import reader, writer
from help import help

class Help_window(QWidget):
    def __init__(self, text):
        super().__init__()
        self.setWindowTitle(text)
        layout = QVBoxLayout()
        layout.addWidget(QLabel(help[text]))
        self.setLayout(layout)

class Table_model(QAbstractTableModel):
    def __init__(self, data):
        super().__init__()
        self._data = data
    
    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        if role in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole):
            return self._data[index.row()][index.column()]
        return None
    
    def flags(self, index):
        if not index.isValid():
            return Qt.ItemFlag.NoItemFlags
        return super().flags(index) | Qt.ItemFlag.ItemIsEditable
    
    def setData(self, index, value, role=Qt.ItemDataRole.EditRole):
        if index.isValid() and role == Qt.ItemDataRole.EditRole:
            row = index.row()
            column = index.column()

            self._data[row][column] = value
            self.dataChanged.emit(index, index, [Qt.ItemDataRole.DisplayRole])
            return True
        return False
        
    rowCount = lambda self, index: len(self._data)
    columnCount = lambda self, index: len(self._data[0]) if self._data else 0

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.w = None
        self.setWindowTitle('CSV Reader')
        self.tab = 'Table'
        self.tabs = QTabWidget()
        self.tabs.setTabPosition(QTabWidget.TabPosition.North)
        self.text = QTextEdit()
        self.table = QTableView()
        self.model = Table_model([])
        self.table.setModel(self.model)
        table_tab = QWidget()
        grid = QGridLayout()
        table_tab.setLayout(grid)
        toolbar = QToolBar()
        grid.addWidget(toolbar, 0, 0, 1, 2)
        grid.addWidget(self.table, 1, 0, 1, 2)
        for i, (j, k) in enumerate(zip(['Insert Column Left', 'Insert Column Right', 'Insert Row Above', 'Insert Row Below', 'Delete Column', 'Delete Row'],
                                    ['addleft.png', 'addright.png', 'addup.png', 'adddown.png', 'deletecolumn.png', 'deleterow.png'])):
            a = QAction(QIcon(k), '', self)
            a.setToolTip(j)
            a.triggered.connect(lambda a=0, i=i//2, k=i%2: (self.add_column, self.add_row, self.delete_item)[i]((True, False)[k]))
            toolbar.addAction(a)
        self.tabs.addTab(table_tab, 'Table')
        self.tabs.addTab(self.text, 'CSV')
        self.tabs.currentChanged.connect(self.changed_tab)
        self.setCentralWidget(self.tabs)
        menu = self.menuBar()
        file_menu = menu.addMenu('&File')
        create = QAction('&Create', self)
        create.triggered.connect(self.create_file)
        file_menu.addAction(create)
        create_blank = QAction('&Create Blank Table', self)
        create_blank.triggered.connect(self.create_blank_file)
        file_menu.addAction(create_blank)
        open_ = QAction('&Open', self)
        open_.triggered.connect(self.open_file)
        file_menu.addAction(open_)
        save = QAction('&Save', self)
        save.triggered.connect(self.save_file)
        file_menu.addAction(save)
        help_menu = menu.addMenu('&Help')
        for i in help:
            action = QAction(f'&{i}', self)
            action.triggered.connect(lambda a, i=i: self.show_help(i))
            help_menu.addAction(action)

    def create_file(self):
        if QMessageBox.question(None, 'Create new file?', 'Create new file?\nIf you create a file, you will lose your current file information. Consider saving your file.', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes:
            self.text.setPlainText('')
            self.model = Table_model([])
            self.table.setModel(self.model)

    def create_blank_file(self):
        if QMessageBox.question(None, 'Create new file?', 'Create new file?\nIf you create a file, you will lose your current file information. Consider saving your file.', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes:
            self.text.setPlainText('""')
            self.model = Table_model([['']])
            self.table.setModel(self.model)

    def open_file(self):
        file = QFileDialog.getOpenFileName(None, 'Open file', '', 'CSV Files (*.csv)')[0]
        if QMessageBox.question(None, 'Open new file?', 'Open new file?\nIf you open a file, you will lose your current file information. Consider saving your file.', QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes:
            with open(file) as f:
                table = list(reader(f))
            with open(file) as f:
                text = f.read()
            with open('transfer.csv', 'w') as f:
                f.write(text)
            longest_row = max([len(i) for i in table]) if table else 0
            for i in table:
                while len(i) < longest_row:
                    i.append('')
            self.text.setPlainText(text)
            self.model = Table_model(table)
            self.table.setModel(self.model)

    def save_file(self):
        file = QFileDialog.getSaveFileName(None, 'Save file', '', 'CSV Files (*.csv)')[0]
        if self.tab == 'Table':
            with open(file, 'w') as f:
                writer(f).writerows(self.model._data)
        else:
            with open(file, 'w') as f:
                f.write(self.text.toPlainText())

    def changed_tab(self, index):
        self.tab = self.tabs.tabText(index)
        if self.tabs.tabText(index) == 'CSV':
            with open('transfer.csv', 'w') as f:
                writer(f).writerows(self.model._data)
            with open('transfer.csv') as f:
                self.text.setPlainText(f.read())
        else:
            with open('transfer.csv', 'w') as f:
                f.write(self.text.toPlainText())
            with open('transfer.csv') as f:
                table = list(reader(f))
            longest_row = max([len(i) for i in table]) if table else 0
            for i in table:
                while len(i) < longest_row:
                    i.append('')
            self.model = Table_model(table)
            self.table.setModel(self.model)

    def add_row(self, above):
        try:
            row = self.table.selectionModel().selectedIndexes()[-1].row()
            row = 0 if row == -1 else row
        except:
            QMessageBox.information(None, 'Empty Table', 'You cannot add a column or row to an empty table. You can use File>Create Blank Table to create a blank table.')
            return
        table = self.model._data
        longest_row = max([len(i) for i in table]) if table else 0
        if above:
            table.insert(row, ['' for i in range(longest_row)])
        else:
            table.insert(row+1, ['' for i in range(longest_row)])
        self.model = Table_model(table)
        self.table.setModel(self.model)

    def add_column(self, left):
        try:
            column = self.table.selectionModel().selectedIndexes()[-1].column()
            column = 0 if column == -1 else column
        except:
            QMessageBox.information(None, 'Empty Table', 'You cannot add a column or row to an empty table. You can use File>Create Blank Table to create a blank table.')
            return
        table = self.model._data
        longest_row = max([len(i) for i in table]) if table else 0
        if left:
            for i in table:
                i.insert(column, '')
        else:
            for i in table:
                i.insert(column+1, '')
        self.model = Table_model(table)
        self.table.setModel(self.model)

    def delete_item(self, is_column):
        try:
            column = self.table.selectionModel().selectedIndexes()[-1].column()
            column = 0 if column == -1 else column
            row = self.table.selectionModel().selectedIndexes()[-1].row()
            row = 0 if row == -1 else row
        except:
            QMessageBox.information(None, 'Empty Table', 'You cannot delete a column or row from an empty table. You can use File>Create Blank Table to create a blank table.')
            return
        table = self.model._data
        if is_column:
            for i in table:
                del i[column]
        else:
            del table[row]
        if not [i for i in table if i != []]:
            table = []
        self.model = Table_model(table)
        self.table.setModel(self.model)

    def show_help(self, help_id):
        if self.w is None:
            self.w = Help_window(help_id)
            self.w.show()

app = QApplication(sys.argv)
window = Window()
window.show()

app.exec()