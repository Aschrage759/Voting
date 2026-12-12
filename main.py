import sys
from PyQt6.QtWidgets import QApplication
from logic 


def main() -> None:
    """Create and display the voting application."""
    app = QApplication(sys.argv)
    window = Logic()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()