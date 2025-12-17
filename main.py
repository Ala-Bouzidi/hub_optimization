import sys
from PyQt5.QtWidgets import QApplication
from gui.main_window import AdvancedHubUI

app = QApplication(sys.argv)
window = AdvancedHubUI()
window.show()
sys.exit(app.exec_())
