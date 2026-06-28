print("=== Patient Triage System ===")

while True:
    name = input("\nPatient name: ")
    age = int(input("Age: "))
    pain_level = int(input("Pain level (0-10): "))
    temperature = float(input("Temperature (°C): "))
    pulse = int(input("Pulse rate (bpm): "))
    shortness_of_breath = input("Shortness of breath (yes/no): ").lower()

    reason = ""

    if shortness_of_breath == "yes":
        category = "IMMEDIATE"
        reason = "Patient has shortness of breath."
    elif pain_level >= 9:
        category = "IMMEDIATE"
        reason = "Extreme pain level."
    elif temperature >= 39:
        category = "URGENT"
        reason = "High fever detected."
    elif pulse >= 120:
        category = "URGENT"
        reason = "High pulse rate detected."
    elif pain_level >= 7:
        category = "URGENT"
        reason = "Severe pain reported."
    elif temperature >= 37.5 or pain_level >= 4:
        category = "NORMAL"
        reason = "Moderate symptoms present."
    else:
        category = "NON-URGENT"
        reason = "Minor symptoms and stable condition."

    print("\n=== TRIAGE RESULT ===")
    print("Patient:", name)
    print("Category:", category)
    print("Reason:", reason)

    another = input("\nDo you want to enter another patient? (yes/no): ").lower()

    if another != "yes":
        print("\nThank you for using the Patient Triage System.")
        break 