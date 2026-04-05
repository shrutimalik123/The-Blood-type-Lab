import random

def blood_lab_game():
    # 1. Biological Rules
    # Who can give to whom? 
    # O- is the Universal Donor. AB+ is the Universal Recipient.
    types = ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"]
    
    # Simple logic: If donor has an antigen the patient lacks, it's a REJECTION.
    # We use a dictionary to define what each type contains.
    blood_data = {
        "O-":  {"antigens": []},
        "O+":  {"antigens": ["Rh"]},
        "A-":  {"antigens": ["A"]},
        "A+":  {"antigens": ["A", "Rh"]},
        "B-":  {"antigens": ["B"]},
        "B+":  {"antigens": ["B", "Rh"]},
        "AB-": {"antigens": ["A", "B"]},
        "AB+": {"antigens": ["A", "B", "Rh"]}
    }

    score = 0
    rounds = 3

    print("--- 🏥 THE BLOOD-TYPE LAB: EMERGENCY ROOM 🏥 ---")
    print("Rule: A patient REJECTS blood if the donor has antigens they don't have.")
    print("Example: A+ cannot give to A- because the donor has 'Rh' and the patient doesn't.")

    # 2. Game Loop
    for r in range(1, rounds + 1):
        patient = random.choice(types)
        donor = random.choice(types)
        
        print(f"\n💉 ROUND {r}: EMERGENCY!")
        print(f"Patient Blood Type: {patient}")
        print(f"Incoming Donor Type: {donor}")
        
        choice = input("Is this transfusion SAFE? (Y/N): ").strip().upper()

        # 3. Transfusion Logic
        # Calculate compatibility: Check if every donor antigen is present in the patient
        is_safe = True
        for antigen in blood_data[donor]["antigens"]:
            if antigen not in blood_data[patient]["antigens"]:
                is_safe = False
                break
        
        # 4. Result Validation
        correct_answer = "Y" if is_safe else "N"
        
        if choice == correct_answer:
            print("✅ SUCCESS: The patient is stable. Great call, Doctor!")
            score += 10
        else:
            reason = "the donor has extra antigens!" if not is_safe else "the patient could have accepted that!"
            print(f"❌ MEDICAL ERROR: That was {('unsafe' if not is_safe else 'safe')}. {reason}")

    # 5. End State
    print(f"\n--- SHIFT COMPLETE ---")
    print(f"Final Reputation Score: {score}/{rounds * 10}")

blood_lab_game()
