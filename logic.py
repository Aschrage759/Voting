import csv
from PyQt6.QtWidgets import QMainWindow
from gui import Ui_MainWindow
from voting import Voting


class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self) -> None:
        """Initialize the voting application."""
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())

        self.__voting = Voting()

        self.label.setText("CANDIDATES")
        self.label_4.setText("Select a Candidate")

        self.__messages = [
            self.label_status,
            self.label_2,
            self.label_3,
            self.label_4,
            self.label_5,
            self.label_6
        ]

        for message in self.__messages:
            message.setGeometry(20, 250, 360, 30)

        self.hide_messages()

        self.button_submit.clicked.connect(self.submit_vote)

        try:
            self.__voting.display_results()

        except (OSError, csv.Error, UnicodeError):
            self.label_5.show()

    def hide_messages(self) -> None:
        """Hide all error and success messages."""
        for message in self.__messages:
            message.hide()

    def submit_vote(self) -> None:
        """Validate voter information and submit the vote."""
        self.hide_messages()

        voter_id = self.input_id.text().strip()

        if not voter_id:
            self.label_2.show()
            return

        # AI assistance was used to improve ID validation.
        if not voter_id.isascii() or not voter_id.isdigit():
            self.label_3.show()
            return

        try:
            if int(voter_id) <= 0:
                self.label_3.show()
                return

            voter_id = str(int(voter_id))

            if self.__voting.already_voted(voter_id):
                self.label_status.show()
                return

            if self.radio_jane.isChecked():
                candidate = "Jane"

            elif self.radio_john.isChecked():
                candidate = "John"

            else:
                self.label_4.show()
                return

            self.__voting.save_vote(voter_id, candidate)

        except ValueError:
            self.label_3.show()
            return

        except (OSError, csv.Error, UnicodeError):
            self.label_5.show()
            return

        self.label_6.show()
        self.reset_inputs()

        try:
            self.__voting.display_results()

        except (OSError, csv.Error, UnicodeError):
            print("Error displaying voting results.")

    def reset_inputs(self) -> None:
        """Clear the voter ID and candidate selection."""
        self.input_id.clear()

        self.radio_jane.setAutoExclusive(False)
        self.radio_john.setAutoExclusive(False)

        self.radio_jane.setChecked(False)
        self.radio_john.setChecked(False)

        self.radio_jane.setAutoExclusive(True)
        self.radio_john.setAutoExclusive(True)

        self.input_id.setFocus()
