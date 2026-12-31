# Kalpavriksha Interiors – Lead Routing and Email Automation

## Project Overview
This project automates customer lead management for Kalpavriksha Interiors using n8n.

The workflow receives website enquiries, identifies the project type, assigns the correct designer, marks high-budget projects as priority, sends email notifications, and updates the lead record.

## Workflow Steps
1. Receive customer details through an n8n Webhook.
2. Generate a unique Lead ID.
3. Use a Switch node to route leads based on project type.
4. Assign Home projects to Designer A.
5. Assign Office projects to Designer B.
6. Check whether the budget is above ₹15 lakh.
7. Mark high-budget leads as Priority.
8. Notify the assigned designer with lead details.
9. Send a confirmation email to the customer with the Lead ID.
10. Update the Google Sheet with assigned_designer and status.

## Routing Rules

| Condition | Action |
|---|---|
| Home project | Designer A |
| Office project | Designer B |
| Budget above ₹15 lakh | Priority |
| Normal budget | Assigned |

## Error Handling
The workflow should handle email and Google Sheets errors without losing the original lead details. Failed operations should be logged for review and retry.

## Testing
Test the workflow using sample Home and Office enquiries with budgets both above and below ₹15 lakh.

Verify designer assignment, priority status, customer confirmation email, designer notification, and Google Sheets updates.

## How to Run
1. Import workflows/lead-routing.json into n8n.
2. Configure the required email and Google Sheets credentials.
3. Set the designer email addresses.
4. Connect the required nodes.
5. Activate the workflow.
6. Send a sample POST request to the webhook URL.
7. Check the execution results and Google Sheet.

## Expected Result
Every valid enquiry should receive a unique Lead ID, be assigned to the correct designer, receive the appropriate priority status, and trigger the required notifications.
