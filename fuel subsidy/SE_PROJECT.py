import math
from datetime import datetime, timedelta

#db

citizens_db = {
    "1": {"name": "Siti (Teacher)", "mykad": "650101-10-5555", "eligible": True},
    "2": {"name": "Ah Meng", "mykad": "900202-10-6666", "eligible": False},
    "3": {"name": "Fraud Tester", "mykad": "888888-88-8888", "eligible": True}
}

#petrol station
stations_db = {
    101: {"name": "Petronas KLCC", "coords": (4.385758, 101.7116)},
    102: {"name": "Petronas Ipoh", "coords": (4.5975, 101.0901)}
}

#for transaction history
transactions_db = [
    {
        "citizen_id": "3",
        "station_id": 101,
        "timestamp": datetime.now() - timedelta(minutes=30) #smth happen 30 mins ago
    }
]

#the algorithm

def check_eligibility(mykad_input): #func for mykad verify
    #searching
    for pid, data in citizens_db.items():
        if data["mykad"] == mykad_input:
            if data["eligible"]:
                return f"[SUCCESS] {data['name']} is ELIGIBLE for subsidy."
            else:
                return f"[INFO] {data['name']} is NOT ELIGIBLE (Market Price)."
    
    return "[ERROR] MyKad number not found in registry."

def calculate_distance(coord1, coord2): #func for distance

    #approx (1 deg lat approx 111km). 
    lat_diff = (coord1[0] - coord2[0]) * 111
    long_diff = (coord1[1] - coord2[1]) * 111
    distance = math.sqrt(lat_diff**2 + long_diff**2)
    return distance

def process_transaction(citizen_id, current_station_id): #func for fraud detection
    current_time = datetime.now()
    current_station = stations_db.get(current_station_id)
    
    if not current_station:
        return "[ERROR] Invalid Station ID."

    print(f"\nProcessing transaction at: {current_station['name']}...")

    #checking trasnaction history
    for txn in transactions_db:
        if txn["citizen_id"] == citizen_id:
            #time check
            time_diff = current_time - txn["timestamp"]
            
            if time_diff < timedelta(hours=1):
                prev_station = stations_db[txn["station_id"]]
                
                #distance check
                dist = calculate_distance(current_station["coords"], prev_station["coords"])
                
                if dist > 100:
                    return (f"FRAUD ALERT OMG SHOOT THEM !!!\n"
                            f"Rule Triggered: Travelled {dist:.2f}km in {time_diff}.\n"
                            f"Impossible travel speed. Transaction BLOCKED.")

    #adding to transaction history
    new_txn = {
        "citizen_id": citizen_id,
        "station_id": current_station_id,
        "timestamp": current_time
    }
    transactions_db.append(new_txn)
    return "[SUCCESS] Transaction Approved. Fuel pump activated."

#console UI

def main():
    while True:
        print("\n" + "="*33)
        print(" FUEL SUBSIDY MANAGEMENT SYSTEM ")
        print("="*33)
        print("1. Citizen: Check Eligibility (MyKad)")
        print("2. Attendant: Process Payment (Fraud Test)")
        print("3. View Database")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ")

        if choice == '1':
            mk = input("Enter MyKad Number (e.g., 650101-10-5555): ")
            print(check_eligibility(mk))
            
        elif choice == '2':
            print("\n--- Simulate Point of Sale ---")
            c_id = input("Enter Citizen ID (1=Siti, 3=FraudTest): ")
            
            print("\nAvailable Stations:")
            print("101: KLCC (Central)")
            print("102: Ipoh (Northern - 44km away)")
            s_id = int(input("Enter Station ID: "))
            
            print("-" * 30)
            result = process_transaction(c_id, s_id)
            print(result)

        elif choice == '3':
            print("\n--- Current Transactions ---")
            for t in transactions_db:
                print(t)
                
        elif choice == '4':
            print("Goodbye :)")
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__": #to run the code straight away when open file
    main()