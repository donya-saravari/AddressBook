import models

def main():
    addressbook = models.AddressBook()
    while True:
        print("choose option:")
        print("1.Add Person")
        print("2.delete person")
        print("3.Search person")
        print("4.display people")
        print("5.Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            addressbook.add_person()
        elif choice == "2":
            f_name = input("Enter person's First Name you  want to delete: ").capitalize()
            addressbook.delete_data(f_name)
        elif choice == "3":
            f_name = input("Enter person's First Name you  want to search: ").capitalize()
            addressbook.search_data(f_name)
        elif choice == "4":
            addressbook.sort_data()
        elif choice == "5":
            print("Exit")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
     main()
