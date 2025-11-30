from student_funds.storage.database import initialize_db
from student_funds.cli import run_menu

def run():
    initialize_db()
    run_menu()

if __name__ == "__main__":
    run()
