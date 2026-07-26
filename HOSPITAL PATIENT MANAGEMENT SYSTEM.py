patients = {}


def add_patient():
    patient_id = int(input("Enter Patient ID: "))

    if patient_id in patients:
        print("Patient ID already exists.")
        return

    patient = {
        "Name": input("Enter Patient Name: "),
        "Age": int(input("Enter Age: ")),
        "Gender": input("Enter Gender: "),
        "Disease": input("Enter Disease: "),
        "Doctor": input("Enter Doctor Name: "),
        "Status": "Admitted"
    }

    patients[patient_id] = patient
    print("Patient added successfully.")


def view_patients():
    if not patients:
        print("No patient records found.")
        return

    for patient_id, patient in patients.items():
        print("\n----------------------------")
        print("Patient ID:", patient_id)
        for key, value in patient.items():
            print(f"{key}: {value}")


def search_patient():
    patient_id = int(input("Enter Patient ID: "))

    patient = patients.get(patient_id)

    if patient:
        print("\n----------------------------")
        print("Patient ID:", patient_id)
        for key, value in patient.items():
            print(f"{key}: {value}")
    else:
        print("Patient not found.")


def update_patient():
    patient_id = int(input("Enter Patient ID: "))

    patient = patients.get(patient_id)

    if patient:
        patient["Name"] = input("Enter New Name: ")
        patient["Age"] = int(input("Enter New Age: "))
        patient["Gender"] = input("Enter New Gender: ")
        patient["Disease"] = input("Enter New Disease: ")
        patient["Doctor"] = input("Enter New Doctor: ")

        print("Patient details updated successfully.")
    else:
        print("Patient not found.")


def discharge_patient():
    patient_id = int(input("Enter Patient ID: "))

    patient = patients.get(patient_id)

    if patient:
        if patient["Status"] == "Discharged":
            print("Patient is already discharged.")
        else:
            patient["Status"] = "Discharged"
            print("Patient discharged successfully.")
    else:
        print("Patient not found.")


def delete_patient():
    patient_id = int(input("Enter Patient ID: "))

    if patient_id in patients:
        del patients[patient_id]
        print("Patient record deleted successfully.")
    else:
        print("Patient not found.")


while True:
    print("\n===== HOSPITAL PATIENT MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Discharge Patient")
    print("6. Delete Patient")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_patient()

    elif choice == 2:
        view_patients()

    elif choice == 3:
        search_patient()

    elif choice == 4:
        update_patient()

    elif choice == 5:
        discharge_patient()

    elif choice == 6:
        delete_patient()

    elif choice == 7:
        print("Thank you!")
        break

    else:
        print("Invalid choice.")