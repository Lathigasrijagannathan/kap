# Test Results – Kalpavriksha Lead Routing

## 1. Home Project Test
- Input project type: Home
- Assigned designer: Designer A
- Expected status: Assigned

## 2. Office Project Test
- Input project type: Office
- Assigned designer: Designer B
- Expected status: Assigned

## 3. Priority Budget Test
- Input budget: INR 18,00,000
- Expected priority: Priority

## 4. Normal Budget Test
- Input budget: INR 12,00,000
- Expected priority: Normal

## 5. Lead ID Test
- Each lead has a unique Lead ID.
- Lead ID is included in the customer confirmation message.

## 6. CSV Storage Test
- Processed lead details are saved in lead-sheet.csv.
- Assigned designer and status are included.

## 7. Notification Test
- Designer notification message is prepared with lead details.
- Customer confirmation message is prepared with the Lead ID.
- Actual email delivery must be verified after configuring n8n email credentials.

## 8. Error Handling
- Processing errors are displayed in the console.
- Original lead details should be retained for retry.

## Conclusion
The Python routing logic and sample lead processing are tested.
Actual email delivery and Google Sheets updates require n8n configuration and execution.
