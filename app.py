# Patient records stored in LIST
patients = []

# Appointments stored in LIST of tuples
appointments = []

# -------- Add Patient --------
def add_patient():
    pid = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    disease = input("Enter Disease: ")

    # Store in list
    patient = [pid, name, age, disease]
    patients.append(patient)

    # Save to file
    with open("add.txt", "a") as file:
        file.write(pid + "," + name + "," + str(age) + "," + disease + "\n")

    print("Patient added and saved successfully!\n")


# -------- View Patients --------
def view_patients():
    try:
        with open("add.txt", "r") as file:
            print("\nPatient Records")
            print("-------------------------")

            for line in file:
                data = line.strip().split(",")
                print("ID:", data[0], "| Name:", data[1], "| Age:", data[2], "| Disease:", data[3])

        print()

    except FileNotFoundError:
        print("No patients found\n")


# -------- Book Appointment --------
def book_appointment():
    pid = input("Enter Patient ID: ")
    doctor = input("Enter Doctor Name: ")
    date = input("Enter Date: ")

    # Store as tuple
    appointment = (pid, doctor, date)
    appointments.append(appointment)

    print("Appointment booked!\n")


# -------- View Appointments --------
def view_appointments():
    if len(appointments) == 0:
        print("No appointments found\n")
    else:
        for a in appointments:
            print("Patient ID:", a[0], "| Doctor:", a[1], "| Date:", a[2])
    print()


# -------- Billing --------
def generate_bill():
    pid = input("Enter Patient ID: ")

    consultation = int(input("Consultation Fee: "))
    medicine = int(input("Medicine Cost: "))

    total = consultation + medicine

    print("\n----- BILL -----")
    print("Patient ID:", pid)
    print("Consultation Fee:", consultation)
    print("Medicine Cost:", medicine)
    print("Total Amount:", total)
    print()


# -------- Main Menu --------
while True:
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Book Appointment")
    print("4. View Appointments")
    print("5. Generate Bill")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        book_appointment()
    elif choice == "4":
        view_appointments()
    elif choice == "5":
        generate_bill()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!\n")