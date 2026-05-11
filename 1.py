from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["studentDB"]
    collection = db["students"]
    print("Connected to MongoDB successfully.\n")
except Exception as e:
    print("Error connecting to MongoDB:", e)

def insert_initial_records():
    """Inserts 3 sample records automatically if the database is empty"""
    if collection.count_documents({}) == 0:
        initial_data = [
            {"name": "Muhammad Faizan", "age": 20, "course": "Computer Science"},
            {"name": "Rana Waleed", "age": 20, "course": "Mathematics"},
            {"name": "Abdullah Bukhari", "age": 19, "course": "Physics"}
        ]
        collection.insert_many(initial_data)
        print("Initial sample records have been inserted.")

def create_student():
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Student Course: ")
    student = {"name": name, "age": age, "course": course}
    collection.insert_one(student)
    print("Student record created successfully.")

def display_all():
    print("\n--- Current Student Records ---")
    for student in collection.find():
        print("Name:", student['name'], "| Age:", student['age'], "| Course:", student['course'])

def search_student():
    name = input("Enter the name of the student to search: ")
    result = collection.find_one({"name": name})
    if result:
        print("Record Found! Age:", result['age'], ", Course:", result['course'])
    else:
        print("No student found with that name.")

def update_student():
    name = input("Enter the name of the student to update: ")
    field = input("What do you want to update? (age/course): ").lower()
    
    if field == 'age' or field == 'course':
        new_value = input("Enter the new value: ")
        if field == 'age':
            new_value = int(new_value)
            
        collection.update_one({"name": name}, {"$set": {field: new_value}})
        print("Student record updated successfully.")
    else:
        print("Invalid field selection.")

def delete_student():
    name = input("Enter the name of the student to delete: ")
    result = collection.delete_one({"name": name})
    if result.deleted_count > 0:
        print("Student record deleted successfully.")
    else:
        print("No student found with that name.")

def menu():
    insert_initial_records()
    
    while True:
        print("\n--- Student Management System Menu ---")
        print("1. Insert New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. Update Student Record")
        print("5. Delete Student Record")
        print("6. Exit")
        
        choice = input("Please select an option (1-6): ")
        
        if choice == '1':
            create_student()
        elif choice == '2':
            display_all()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Closing the program. Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    menu()