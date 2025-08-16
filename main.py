# main.py
import sys
import os
from PyQt5.QtWidgets import QApplication

# Add the project root to the Python path to resolve 'src' module imports
# This assumes main.py is in the project root directory.
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.view.main_window import MainWindow
from src.controller.main_controller import MainController

def main():
    """
    Main function to initialize and run the calculus calculator application.
    """
    app = QApplication(sys.argv) # Create the QApplication instance
    window = MainWindow()        # Create an instance of the main window (GUI)
    controller = MainController(window) # Create the controller and pass the view to it
    # Removed sidebar update, now uses dialog
    window.show()                # Display the main window
    sys.exit(app.exec_())        # Start the application event loop

if __name__ == "__main__":
    main()
