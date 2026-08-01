from insert_data import insert_data
from view_data import view_data
from search_data import search_data
from update_data import update_data
from delete_data import delete_data
from statistics import show_statistics
from fairness import check_fairness
from export_csv import export_csv
while True:
    print("\n===== LOCAL RENT FAIRNESS TRACKER =====")
    print("1. Add Rental")
    print("2. View Rentals")
    print("3. Search Rental")
    print("4. Update Rental")
    print("5. Delete Rental")
    print("6. Statistics")
    print("7. Fairness Check")
    print("8. Export to CSV")
    print("9. Exit")

    choice = input("Enter your choice (1-9): ")

    if choice == "1":
        insert_data()

    elif choice == "2":
        view_data()

    elif choice == "3":
        search_data()

    elif choice == "4":
        update_data()

    elif choice == "5":
        delete_data()

    elif choice == "6":
        show_statistics()

    elif choice == "7":
        check_fairness()

    elif choice == "8":
        export_csv()

    elif choice == "9":
        print("Thank you for using Local Rent Fairness Tracker.")
        break

    else:
        print("Invalid Choice! Please try again.")