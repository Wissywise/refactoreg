"""
Digital Toolbox: Equipment Status Tracker
You're working as a systems support engineer for a digital lab maintenance team. Your company keeps an equipment
inventory stored in nested dictionaries. Each category like "Tools", "Cables", and "Sensors" contains items marked
either as "Working" or "Faulty". Your job is to create a status report for each category: Count how many items are working.
If a category has 0 working items, try to replace it with a backup dictionary. If more than 1 faulty item is found in
any category, immediately skip further checking using break. Use continue to skip any irrelevant or unsupported
item types in the future. You will use everything you've learned so far: nested dictionaries, conditions,
break/continue, and dictionary operations.

Program Output: Too many faulty items in Cables, skipping further checks.
Final Equipment Status Report:
Tools: 2 items working
Cables: Replaced with backup
Sensors: 2 items working
"""

# The main inventory and a backup for failing categories
inventory = {
    "Tools": {"Screwdriver": "Working", "Drill": "Working", "Saw": "Faulty"},
    "Cables": {"HDMI": "Faulty", "Ethernet": "Faulty", "USB-C": "Working"},
    "Sensors": {"Motion": "Working", "Temperature": "Working", "Pressure": "Faulty"}
}

backup_inventory = {"Cables": "Replaced with backup"}

# This will store our final report results
report = {}

for category, items in inventory.items():
    # Defensive check: if it's not a dictionary, skip it using continue
    if not isinstance(items, dict):
        continue

    working_count = 0
    faulty_count = 0

    for item_name, status in items.items():
        if status == "Working":
            working_count += 1
        elif status == "Faulty":
            faulty_count += 1

        # Rule: If more than 1 faulty item is found, stop checking this category
        if faulty_count > 1:
            print(f"Too many faulty items in {category}, skipping further checks.")
            break

    # Logic for generating the report entry
    if faulty_count > 1:
        # Check if we have a backup for this specific failed category
        if category in backup_inventory:
            report[category] = backup_inventory[category]
        else:
            report[category] = "Offline (No Backup)"
    elif working_count == 0:
        report[category] = "Replaced with backup"
    else:
        report[category] = f"{working_count} items working"

# Final Output Display
print("\nFinal Equipment Status Report:")
for category, status in report.items():
    print(f"{category}: {status}")

#--------------------------------------------------------------------------------------------------------------------

import datetime

# 1. Define the Data (The missing 'report' variable)
inventory = {
    "Tools": {"Screwdriver": "Working", "Drill": "Working", "Saw": "Faulty"},
    "Cables": {"HDMI": "Faulty", "Ethernet": "Faulty", "USB-C": "Working"},
    "Sensors": {"Motion": "Working", "Temperature": "Working", "Pressure": "Faulty"}
}

# 2. Process the inventory to create the 'report'
report = {}
for category, items in inventory.items():
    working_count = sum(1 for status in items.values() if status == "Working")
    faulty_count = sum(1 for status in items.values() if status == "Faulty")

    if faulty_count > 1:
        report[category] = "Replaced with backup"
    else:
        report[category] = f"{working_count} items working"


# 3. Define the Logging Function
def generate_log_file(report_data, filename="maintenance_log.txt"):
    """Saves the status report to a timestamped text file."""
    try:
        with open(filename, "w") as file:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"SYSTEM MAINTENANCE LOG\n")
            file.write(f"Timestamp: {timestamp}\n")
            file.write("-" * 30 + "\n")

            for category, status in report_data.items():
                file.write(f"{category}: {status}\n")

            file.write("-" * 30 + "\n")
            file.write("End of Report\n")

        return f"Successfully saved to {filename}"

    except Exception as e:
        return f"Error writing to file: {e}"


# 4. Execute the logging (Now 'report' is defined!)
log_status = generate_log_file(report)
print(log_status)

#----------------------------------------------------------------------------------------------------------

import datetime


def process_inventory(inventory_data):
    """Business logic to categorize equipment status."""
    report = {}
    for category, items in inventory_data.items():
        working_count = sum(1 for status in items.values() if status == "Working")
        faulty_count = sum(1 for status in items.values() if status == "Faulty")

        if faulty_count > 1:
            report[category] = "Replaced with backup"
        else:
            report[category] = f"{working_count} items working"
    return report


def generate_log_file(report_data, filename="maintenance_log.txt"):
    """File handling logic to save the report."""
    try:
        with open(filename, "w") as file:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"SYSTEM MAINTENANCE LOG\nTimestamp: {timestamp}\n")
            file.write("-" * 30 + "\n")
            for category, status in report_data.items():
                file.write(f"{category}: {status}\n")
            file.write("-" * 30 + "\nEnd of Report\n")
        return True
    except Exception as e:
        print(f"Error writing to file: {e}")
        return False


def main():
    """Main execution point of the script."""
    # Data is kept inside main to avoid global variable issues
    inventory = {
        "Tools": {"Screwdriver": "Working", "Drill": "Working", "Saw": "Faulty"},
        "Cables": {"HDMI": "Faulty", "Ethernet": "Faulty", "USB-C": "Working"},
        "Sensors": {"Motion": "Working", "Temperature": "Working", "Pressure": "Faulty"}
    }

    print("Step 1: Processing Inventory...")
    final_report = process_inventory(inventory)

    print("Step 2: Generating Log File...")
    success = generate_log_file(final_report)

    if success:
        print("Success: Maintenance log is ready.")
    else:
        print("Failure: Check system permissions.")


# This tells Python: "Only run the main() function if this file is run directly"
if __name__ == "__main__":
    main()