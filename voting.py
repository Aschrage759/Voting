import csv
from pathlib import Path


class Voting:

    def __init__(self) -> None:
        """Initialize the voting file."""
        self.__vote_file = Path(__file__).with_name("votes.csv")

    def get_votes(self) -> list:
        """Return all saved voting records."""
        votes = []

        if self.__vote_file.exists():
            with open(self.__vote_file, "r", newline="") as file:
                reader = csv.reader(file)

                for row in reader:
                    if len(row) == 2:
                        if row[1] == "John" or row[1] == "Jane":
                            votes.append(row)

        return votes

    def already_voted(self, voter_id: str) -> bool:
        """Check whether a voter ID has already been used."""
        for vote in self.get_votes():
            if vote[0].lstrip("0") == voter_id:
                return True

        return False

    def save_vote(self, voter_id: str, candidate: str) -> None:
        """Save a vote to the CSV file."""
        with open(self.__vote_file, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([voter_id, candidate])

    # AI assistance was used to expand the voting results.
    def display_results(self) -> None:
        """Display voting history and totals in the console."""
        john_votes = 0
        jane_votes = 0

        votes = self.get_votes()

        print("\n----------------------------------")
        print("VOTING HISTORY")
        print("----------------------------------")

        for vote in votes:
            voter_id = vote[0]
            candidate = vote[1]

            print(f"ID: {voter_id} | Voted for: {candidate}")

            if candidate == "John":
                john_votes += 1

            elif candidate == "Jane":
                jane_votes += 1

        total_votes = john_votes + jane_votes

        print("----------------------------------")
        print("VOTING RESULTS")
        print("----------------------------------")
        print(f"John Votes: {john_votes}")
        print(f"Jane Votes: {jane_votes}")
        print(f"Total Votes: {total_votes}")
        print("----------------------------------")
