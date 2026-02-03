import sys
import requests
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QVBoxLayout,
    QFileDialog,
    QMessageBox,
    QDesktopWidget,
)

API_URL = "http://127.0.0.1:8000/api/upload/"
TOKEN = "3c65da0d4cb212ba1dad35b06bdfd780a2dce47a"   


class DesktopApp(QWidget):
    def __init__(self):
        super().__init__()

        # Window setup
        self.setWindowTitle("Chemical Equipment Visualizer - Desktop")
        self.setMinimumSize(600, 400)

        # Center window on screen
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

        # Layout
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(50, 50, 50, 50)

        # Upload button
        self.upload_btn = QPushButton("Upload CSV File")
        self.upload_btn.setFixedHeight(55)
        self.upload_btn.setStyleSheet("""
            QPushButton {
                font-size: 16px;
                background-color: #1976D2;
                color: white;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #1565C0;
            }
        """)
        self.upload_btn.clicked.connect(self.upload_csv)

        layout.addWidget(self.upload_btn)
        self.setLayout(layout)

    def upload_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )

        if not file_path:
            return

        try:
            with open(file_path, "rb") as f:
                response = requests.post(
                    API_URL,
                    files={"file": f},
                    headers={"Authorization": f"Token {TOKEN}"},
                )

            if response.status_code != 200:
                QMessageBox.critical(
                    self,
                    "Upload Failed",
                    "Could not upload file.\nCheck backend and token.",
                )
                return

            data = response.json()
            self.show_chart(data["type_distribution"])

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def show_chart(self, distribution):
        types = list(distribution.keys())
        counts = list(distribution.values())

        plt.figure(figsize=(8, 5))
        plt.bar(types, counts)
        plt.title("Equipment Type Distribution")
        plt.xlabel("Equipment Type")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DesktopApp()
    window.show()
    sys.exit(app.exec_())
