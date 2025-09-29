import json

class AddressBook:
    def __init__(self):
        self.people ={
            "Ali": {
                "First Name": "Ali",
                "Last Name": "Ahmadi",
                "PhoneNumber": "912-1234567",
                "Email": "ali.ahmadi@example.com"
            },
            "Sara": {
                "First Name": "Sara",
                "Last Name": "Mohammadi",
                "PhoneNumber": "913-2345678",
                "Email": "sara.mohammadi@example.com"
            },
            "Reza": {
                "First Name": "Reza",
                "Last Name": "Karimi",
                "PhoneNumber": "914-3456789",
                "Email": "reza.karimi@example.com"
            },
            "Zahra": {
                "First Name": "Zahra",
                "Last Name": "Hosseini",
                "PhoneNumber": "915-4567890",
                "Email": "zahra.hosseini@example.com"
            },
            "Mohammad": {
                "First Name": "Mohammad",
                "Last Name": "Jalili",
                "PhoneNumber": "916-5678901",
                "Email": "mohammad.jalili@example.com"
            },
            "Fatemeh": {
                "First Name": "Fatemeh",
                "Last Name": "Nouri",
                "PhoneNumber": "917-6789012",
                "Email": "fatemeh.nouri@example.com"
            },
            "Amir": {
                "First Name": "Amir",
                "Last Name": "Sadeghi",
                "PhoneNumber": "918-7890123",
                "Email": "amir.sadeghi@example.com"
            },
            "Niloofar": {
                "First Name": "Niloofar",
                "Last Name": "Ahmadzadeh",
                "PhoneNumber": "919-8901234",
                "Email": "niloofar.ahmadzadeh@example.com"
            },
            "Omid": {
                "First Name": "Omid",
                "Last Name": "Shafiei",
                "PhoneNumber": "920-9012345",
                "Email": "omid.shafiei@example.com"
            },
            "Leila": {
                "First Name": "Leila",
                "Last Name": "Tavakoli",
                "PhoneNumber": "921-0123456",
                "Email": "leila.tavakoli@example.com"
            },
            "Saeed": {
                "First Name": "Saeed",
                "Last Name": "Khodadadi",
                "PhoneNumber": "922-1234567",
                "Email": "saeed.khodadadi@example.com"
            },
            "Yasaman": {
                "First Name": "Yasaman",
                "Last Name": "Soleimani",
                "PhoneNumber": "923-2345678",
                "Email": "yasaman.soleimani@example.com"
            },
            "Kaveh": {
                "First Name": "Kaveh",
                "Last Name": "Gholami",
                "PhoneNumber": "924-3456789",
                "Email": "kaveh.gholami@example.com"
            },
            "Shirin": {
                "First Name": "Shirin",
                "Last Name": "Bayat",
                "PhoneNumber": "925-4567890",
                "Email": "shirin.bayat@example.com"
            },
            "Navid": {
                "First Name": "Navid",
                "Last Name": "Kazemi",
                "PhoneNumber": "926-5678901",
                "Email": "navid.kazemi@example.com"
            },
            "Parisa": {
                "First Name": "Parisa",
                "Last Name": "Moghadam",
                "PhoneNumber": "927-6789012",
                "Email": "parisa.moghadam@example.com"
            },
            "Hassan": {
                "First Name": "Hassan",
                "Last Name": "Rezaei",
                "PhoneNumber": "928-7890123",
                "Email": "hassan.rezaei@example.com"
            },
            "Mina": {
                "First Name": "Mina",
                "Last Name": "Zarei",
                "PhoneNumber": "929-8901234",
                "Email": "mina.zarei@example.com"
            },
            "Samira": {
                "First Name": "Samira",
                "Last Name": "Tabatabai",
                "PhoneNumber": "930-9012345",
                "Email": "samira.tabatabai@example.com"
            },
            "Farid": {
                "First Name": "Farid",
                "Last Name": "Peymani",
                "PhoneNumber": "931-0123456",
                "Email": "farid.peymani@example.com"
            }
        }
    def add_person(self):
        try:
            f_name = self.check_data(input("Enter First Name: ").capitalize())
            if not f_name:
               return
            l_name = self.check_data(input("Enter Last Name: ").capitalize())
            if not l_name:
                return
            phonenum = input("Enter Phone Number: ")
            email = input("Enter Email Address: ").lower()
            #new_index = len(self.people)+1
            #indexKey =f"person_{new_index}"
            self.people[f_name] = {
               "First Name": f_name,
                "Last Name": l_name,
               "PhoneNumber": phonenum,
              "Email" : email,
            }
            print(f"{f_name} information added")
        except ValueError as e:
            print(f"Error: {e}")
    def show_json_data(self):
        print(json.dumps(self.people, indent=4 , sort_keys=True))
    @staticmethod
    def check_data(input_string):
        if not  input_string.isalpha() or not input_string.strip():
            raise ValueError("Name must be alphanumeric and non empty")
        return input_string
    def sort_data(self):
        sorted_people = dict(
         sorted(self.people.items(), key=lambda item: item[1]['First Name']))
        #print(f"Sorted information: {sorted_people}")
        self.people = sorted_people
        for f_name, info in sorted_people.items():
         print(f"First Name: {info['First Name']} Last Name: {info['Last Name']} Phone Number: {info['PhoneNumber']} Email: {info['Email']}")
    def delete_data(self, f_name):
        if f_name in self.people:
            del self.people[f_name]
            print(f"{f_name} informations deleted")
        else:
            print(f"person {f_name} not found")
    def search_data(self, f_name):
        if f_name in self.people:
            info = self.people[f_name]
            print(f"First Name: {f_name}, Last Name: {info['Last Name']}, Phone Number: {info['PhoneNumber']} email: {info['Email']}")
        else:
            print(f"person {f_name} not found")
def main():
    addressbook = AddressBook()
    while True:
        try:
            print("choose option:")
            print("1.Add Person")
            print("2.delete person")
            print("3.Search person")
            print("4.display people")
            print("5.Display Json File")
            print("6.Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                addressbook.add_person()
            elif choice == "2":
                f_name = addressbook.check_data(input("Enter person's First Name you  want to delete: ").capitalize())
                if not f_name:
                    return
                addressbook.delete_data(f_name)
            elif choice == "3":
                f_name = addressbook.check_data(input("Enter person's First Name you  want to search: ").capitalize())
                if not f_name:
                    return
                addressbook.search_data(f_name)
            elif choice == "4":
                addressbook.sort_data()
            elif choice == "5":
                addressbook.show_json_data()
            elif choice == "6":
                print("Exit")
                break
            else:
                print("Invalid choice")
        except ValueError as e:
            print(f"Error: {e}")
if __name__ == "__main__":
     main()
