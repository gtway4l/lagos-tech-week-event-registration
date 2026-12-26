
import csv


# ==========================================
# PHASE 1: CLASSES
# ==========================================

class Attendee:
    total_registered = 0

    def __init__(self, name, email, phone, ticket_type):
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type

        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) — {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type
        }


class Session:
    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []

    def __str__(self):
        return (
            f"{self.title} by {self.speaker} — "
            f"{len(self.attendees)}/{self.capacity} seats taken"
        )

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):
        if attendee.email in self.attendees:
            print("This attendee is already registered for this session.")
            return False

        if self.is_full():
            print("Sorry, this session is full.")
            return False

        self.attendees.append(attendee.email)
        print(f"{attendee.name} successfully signed up for {self.title}.")
        return True

    def remove_attendee(self, email):
        if email in self.attendees:
            self.attendees.remove(email)
            return True

        return False


# ==========================================
# PHASE 2: REGISTRATION FUNCTIONS
# ==========================================

def register_attendee(attendees):
    name = input("Enter attendee name: ").strip()
    email = input("Enter email address: ").strip().lower()
    phone = input("Enter phone number: ").strip()

    if email in attendees:
        print("This email is already registered.")
        return

    ticket_type = input("Enter ticket type (Regular/VIP): ").strip().capitalize()

    if ticket_type not in ["Regular", "Vip"]:
        print("Invalid ticket type. Please enter Regular or VIP.")
        return

    if ticket_type == "Vip":
        ticket_type = "VIP"

    attendee = Attendee(name, email, phone, ticket_type)
    attendees[email] = attendee

    print(f"Registration successful! Welcome, {name}.")


def sign_up_for_session(attendees, sessions):
    email = input("Enter your registered email: ").strip().lower()

    if email not in attendees:
        print("Attendee not found. Please register first.")
        return

    print("\nAvailable sessions:")
    for title, session in sessions.items():
        print(f"- {title}: {session.available_seats()} seats available")

    title = input("\nEnter session title: ").strip()

    # Find the session without requiring exact letter casing
    matching_title = None

    for session_title in sessions:
        if session_title.lower() == title.lower():
            matching_title = session_title
            break

    if matching_title is None:
        print("Session not found.")
        return

    attendee = attendees[email]
    sessions[matching_title].add_attendee(attendee)


def search_attendee(attendees, query):
    query = query.lower()
    results = []

    for attendee in attendees.values():
        if (
            query in attendee.name.lower()
            or query in attendee.email.lower()
        ):
            results.append(attendee)

    return results


def find_attendee_sessions(sessions, email):
    signed_up_sessions = []

    for title, session in sessions.items():
        if email.lower() in session.attendees:
            signed_up_sessions.append(title)

    return signed_up_sessions


# ==========================================
# PHASE 3: PERSISTENCE AND REPORT
# ==========================================

def save_attendees(attendees, filename="attendees.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["name", "email", "phone", "ticket_type"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for attendee in attendees.values():
            writer.writerow(attendee.to_dict())

    print(f"Attendees saved successfully to {filename}.")


def load_attendees(filename="attendees.csv"):
    attendees = {}

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                attendee = Attendee(
                    row["name"],
                    row["email"],
                    row["phone"],
                    row["ticket_type"]
                )

                attendees[attendee.email] = attendee

    except FileNotFoundError:
        print("No previous attendee records found. Starting fresh.")

    return attendees


def event_summary(sessions, attendees):
    print("\n" + "=" * 55)
    print("             LAGOS TECH WEEK SUMMARY")
    print("=" * 55)

    print("\nSESSION ENROLMENT")
    print("-" * 55)

    for session in sessions.values():
        status = " [FULL]" if session.is_full() else ""

        print(
            f"{session.title} | {session.speaker} | "
            f"{len(session.attendees)}/{session.capacity} seats"
            f"{status}"
        )

    total_signups = sum(
        len(session.attendees) for session in sessions.values()
    )

    vip_count = sum(
        1 for attendee in attendees.values()
        if attendee.ticket_type == "VIP"
    )

    print("\n" + "-" * 55)
    print(f"Total registered attendees: {len(attendees)}")
    print(f"Total session sign-ups: {total_signups}")
    print(f"VIP attendees: {vip_count}")
    print("=" * 55)


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    # Create the conference sessions
    sessions = {
        "Introduction to AI": Session(
            "Introduction to AI", "Dr. Bello", 30
        ),

        "Python for Beginners": Session(
            "Python for Beginners", "Ada Nwosu", 25
        ),

        "Building Tech Startups": Session(
            "Building Tech Startups", "Tunde Adebayo", 40
        )
    }

    # Load previous attendee records
    attendees = load_attendees()

    while True:
        print("\n================================")
        print("       LAGOS TECH WEEK")
        print("    EVENT REGISTRATION SYSTEM")
        print("================================")
        print("1. Register Attendee")
        print("2. Sign Up for Session")
        print("3. Search Attendee")
        print("4. Event Summary")
        print("5. Save & Exit")
        print("================================")

        try:
            choice = int(input("Select an option (1-5): "))

            if choice == 1:
                register_attendee(attendees)

            elif choice == 2:
                sign_up_for_session(attendees, sessions)

            elif choice == 3:
                query = input(
                    "Enter attendee name or email to search: "
                ).strip()

                results = search_attendee(attendees, query)

                if results:
                    print("\nSearch results:")
                    for attendee in results:
                        print(attendee)

                        session_list = find_attendee_sessions(
                            sessions, attendee.email
                        )

                        if session_list:
                            print("Sessions:", ", ".join(session_list))
                        else:
                            print("Sessions: None")

                else:
                    print("No matching attendee found.")

            elif choice == 4:
                event_summary(sessions, attendees)

            elif choice == 5:
                save_attendees(attendees)
                print("Thank you for using Lagos Tech Week Registration!")
                break

            else:
                print("Invalid option. Please select a number from 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a number.")

        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Please choose Save & Exit to save records.")

        except Exception as error:
            print(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    main()
