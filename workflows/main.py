"""AAE-216-W2-03: Kalpavriksha Lead Routing and Email Automation"""

import csv
import json
from pathlib import Path
from datetime import datetime

OUTPUT_FILE = Path("lead-sheet.csv")

def process_lead(lead):
    """Assign a designer and determine lead priority."""

    project_type = lead["project_type"].strip().lower()
    budget = float(lead["budget_inr"])

    if project_type == "home":
        designer = "Designer A"
    elif project_type == "office":
        designer = "Designer B"
    else:
        designer = "Unassigned"

    priority = budget > 1500000

    lead["assigned_designer"] = designer
    lead["priority"] = "Priority" if priority else "Normal"
    lead["status"] = "Priority" if priority else "Assigned"

    return lead


def save_lead(lead):
    """Save or update the lead record in the CSV sheet."""

    file_exists = OUTPUT_FILE.exists()

    with OUTPUT_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=lead.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(lead)


def create_notification_messages(lead):
    """Prepare messages for the designer and customer."""

    designer_message = (
        f"New lead received: {lead['name']}. "
        f"Lead ID: {lead['lead_id']}. "
        f"Project: {lead['project_type']}. "
        f"Budget: INR {lead['budget_inr']}. "
        f"Priority: {lead['priority']}."
    )

    customer_message = (
        f"Dear {lead['name']}, thank you for contacting "
        f"Kalpavriksha Interiors. Your enquiry has been received. "
        f"Your Lead ID is {lead['lead_id']}. "
        "Our design team will contact you soon."
    )

    return designer_message, customer_message


def main():
    sample_leads = [
        {
            "lead_id": "KVI-1001",
            "received_at": datetime.now().isoformat(),
            "name": "Divya",
            "email": "divya@example.com",
            "phone": "9876543210",
            "project_type": "home",
            "budget_inr": 1800000,
            "area": "Chennai"
        },
        {
            "lead_id": "KVI-1002",
            "received_at": datetime.now().isoformat(),
            "name": "Karthik",
            "email": "karthik@example.com",
            "phone": "9876543211",
            "project_type": "office",
            "budget_inr": 1200000,
            "area": "Ambattur"
        }
    ]

    for lead in sample_leads:
        try:
            processed_lead = process_lead(lead)
            save_lead(processed_lead)

            designer_message, customer_message = (
                create_notification_messages(processed_lead)
            )

            print("\nLead processed successfully")
            print(json.dumps(processed_lead, indent=4))
            print("\nDesigner notification:")
            print(designer_message)
            print("\nCustomer confirmation:")
            print(customer_message)

        except (KeyError, ValueError, OSError) as error:
            print(f"Lead processing error: {error}")
            print("Keep the original lead details for retry.")

    print("\nLead processing completed.")


if __name__ == "__main__":
    main()
