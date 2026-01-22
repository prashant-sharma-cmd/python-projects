import sys
import mysql.connector
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtWidgets import QApplication, QLabel, \
    QGridLayout, QLineEdit, QPushButton, QMainWindow, QTableWidget, \
    QTableWidgetItem, QDialog, QVBoxLayout, QComboBox, QToolBar, \
    QStatusBar, QMessageBox

class DatabaseConnection:
    def __init__(self, host='localhost', user='root', password='pythoncourse',
                 database='school'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def connect(self):
        connect = mysql.connector.connect(host=self.host, user=self.user,
                                          password=self.password, database=self.database)
        return connect


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Management System")
        self.setMinimumSize(600, 600)

        file_menu_item = self.menuBar().addMenu("&File")
        help_menu_item = self.menuBar().addMenu("&Help")
        edit_menu_item = self.menuBar().addMenu("&Edit")

        add_student_action = QAction(QIcon("icons/add.png"),"Add Student", self)
        add_student_action.triggered.connect(self.insert_data) # type: ignore
        file_menu_item.addAction(add_student_action)

        about_action = QAction("About", self)
        about_action.triggered.connect(self.about) # type: ignore
        help_menu_item.addAction(about_action)

        search_action = QAction(QIcon("icons/search.png"),"Search", self)
        search_action.triggered.connect(self.search_data) # type: ignore
        edit_menu_item.addAction(search_action)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id", "Name", "Course", "Mobile"))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

        # Create Toolbar and Add Toolbar Elements
        toolbar = QToolBar()
        toolbar.setMovable(True)
        self.addToolBar(toolbar)

        toolbar.addAction(add_student_action)
        toolbar.addAction(search_action)

        # Create status bar and add status bar elements
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)

        # Detect a cell click
        self.table.cellClicked.connect(self.cell_clicked) # type: ignore

    def cell_clicked(self):
        edit_button = QPushButton("Edit Record")
        edit_button.clicked.connect(self.edit_data)  # type: ignore

        delete_button = QPushButton("Delete Record")
        delete_button.clicked.connect(self.delete_data) # type: ignore

        children = self.findChildren(QPushButton)
        if children:
            for child in children:
                self.statusbar.removeWidget(child)

        self.statusbar.addWidget(edit_button)
        self.statusbar.addWidget(delete_button)

    def load_data(self):
        connection = DatabaseConnection().connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students")
        result = cursor.fetchall()
        self.table.setRowCount(0)
        for row_number, row_data in enumerate(result):
            self.table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.table.setItem(row_number, column_number, QTableWidgetItem(str(data)))
        connection.close()

    @staticmethod
    def about():
        dialog = AboutDialogBox()
        dialog.exec()

    @staticmethod
    def insert_data():
        dialog = InsertDialog()
        dialog.exec()

    @staticmethod
    def search_data():
        dialog = SearchDialog()
        dialog.exec()

    @staticmethod
    def edit_data():
        dialog = EditDialog()
        dialog.exec()

    @staticmethod
    def delete_data():
        dialog = DeleteDialog()
        dialog.exec()


class AboutDialogBox(QMessageBox):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("About")
        content = """
        This app was created during "The Python Mega Course".
        Feel free to modify and reuse this app.
        """
        self.setText(content)



class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Insert Student Data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)

        layout = QVBoxLayout()

        # Add Student Name Widget
        self.student_name = QLineEdit()
        self.student_name.setPlaceholderText("Name")
        layout.addWidget(self.student_name)

        # Add Combo Box of Subjects
        self.course_name = QComboBox()
        courses = ["Biology", "Astronomy", "Math", "Physics", "Theology"]
        self.course_name.addItems(courses)
        layout.addWidget(self.course_name)

        # Add Mobile Number Widget
        self.mobile_num = QLineEdit()
        self.mobile_num.setPlaceholderText("Mobile Number")
        layout.addWidget(self.mobile_num)

        # Add a Submit Button
        button = QPushButton("Register")
        button.clicked.connect(self.add_student) # type: ignore
        layout.addWidget(button)

        self.setLayout(layout)

    def add_student(self):
        name = self.student_name.text()
        course = self.course_name.itemText(self.course_name.currentIndex())
        mobile = self.mobile_num.text()
        connection = DatabaseConnection().connect()
        cursor = connection.cursor()
        cursor.execute("INSERT INTO students (name, course, mobile) VALUES (%s, %s, %s)",
                       (name, course, mobile))
        connection.commit()
        cursor.close()
        connection.close()
        main_window.load_data()


class SearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Student Data")
        self.setFixedWidth(200)
        self.setFixedHeight(200)

        layout = QVBoxLayout()

        # Adding Search Field
        self.search_name = QLineEdit()
        self.search_name.setPlaceholderText("Search Name")
        layout.addWidget(self.search_name)

        # Add a search button
        self.button = QPushButton("Search")
        self.button.clicked.connect(self.search) # type: ignore
        layout.addWidget(self.button)


        self.setLayout(layout)

    def search(self):
        name = self.search_name.text()
        items = main_window.table.findItems(name, Qt.MatchFlag.MatchFixedString)
        for item in items:
            main_window.table.item(item.row(), 1).setSelected(True)


class EditDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Edit Student Data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)

        layout = QVBoxLayout()

        # Getting the selected row of data
        index = main_window.table.currentRow()
        self.student_id = main_window.table.item(index, 0).text()
        name = main_window.table.item(index, 1).text()
        course = main_window.table.item(index, 2).text()
        mobile = main_window.table.item(index, 3).text()

        # Show Student Name Widget
        self.student_name = QLineEdit(name)
        self.student_name.setPlaceholderText("Name")
        layout.addWidget(self.student_name)

        # Show Combo Box of Subjects
        self.course_name = QComboBox()
        courses = ["Biology", "Astronomy", "Math", "Physics", "Theology"]
        self.course_name.addItems(courses)
        self.course_name.setCurrentText(course)
        layout.addWidget(self.course_name)

        # Show Mobile Number Widget
        self.mobile_num = QLineEdit(mobile)
        self.mobile_num.setPlaceholderText("Mobile Number")
        layout.addWidget(self.mobile_num)

        # Show a Submit Button
        button = QPushButton("Update")
        button.clicked.connect(self.update_student) # type: ignore
        layout.addWidget(button)

        self.setLayout(layout)

    def update_student(self):
        student_id = self.student_id
        name = self.student_name.text()
        course = self.course_name.itemText(self.course_name.currentIndex())
        mobile = self.mobile_num.text()
        connection = DatabaseConnection().connect()
        cursor = connection.cursor()
        cursor.execute(
                "UPDATE students SET name = %s, course = %s, mobile = %s WHERE id = %s",
                (name, course, mobile, student_id))
        connection.commit()
        cursor.close()
        connection.close()
        main_window.load_data()


class DeleteDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Delete Student Data")

        layout = QGridLayout()

        # Getting the selected row of data
        index = main_window.table.currentRow()
        self.student_id = main_window.table.item(index, 0).text()

        # Adding Widgets
        confirm_label = QLabel("Are you sure you want to delete?")
        yes_button = QPushButton("Yes")
        yes_button.clicked.connect(self.delete_data) # type: ignore
        no_button = QPushButton("No")
        no_button.clicked.connect(self.close_window) # type: ignore

        layout.addWidget(confirm_label, 0, 0, 1, 2)
        layout.addWidget(yes_button, 1, 0)
        layout.addWidget(no_button, 1, 1)

        self.setLayout(layout)

    def delete_data(self):
        connection = DatabaseConnection().connect()
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM students WHERE id = %s",
            (self.student_id, ))
        connection.commit()
        cursor.close()
        connection.close()
        main_window.load_data()

        self.close()

        confirmation_widget = QMessageBox()
        confirmation_widget.setWindowTitle("Success")
        confirmation_widget.setText("Data was successfully deleted!")
        confirmation_widget.exec()

    def close_window(self):
        self.close()



app = QApplication(sys.argv)
main_window = MainWindow()
main_window.show()
main_window.load_data()
sys.exit(app.exec())
