import sys
from PyQt6 import QtWidgets
from ui_mainwindow import Ui_Dialog


class MiVentana(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # Conectar el botón Enviar
        self.ui.pushButton.clicked.connect(self.enviar)

    def enviar(self):
        nombre = self.ui.lineEdit.text()
        apellido = self.ui.lineEdit_2.text()

        mensaje = f"Hola {nombre} {apellido}"

        QtWidgets.QMessageBox.information(
            self,
            "Mensaje",
            mensaje
        )


app = QtWidgets.QApplication(sys.argv)

ventana = MiVentana()
ventana.show()

sys.exit(app.exec())
