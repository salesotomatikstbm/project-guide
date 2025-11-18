# Important Dates Reminder
def date_reminder():
    # Sample important dates
    important_dates = [
        {"date": "2024-12-25", "event": "Christmas", "type": "Holiday"},
        {"date": "2024-09-15", "event": "Project Submission", "type": "Academic"},
        {"date": "2024-08-15", "event": "Independence Day", "type": "Holiday"}
    ]
    
    print("=== DATE REMINDER ===")
    
    while True:
        print("\n1. Add New Date")
        print("2. View All Dates")
        print("3. Check Today's Events")
        print("4. Exit")
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # Add new date
            new_date = input("Enter date (YYYY-MM-DD): ")
            new_event = input("Enter event name: ")
            event_type = input("Enter event type: ")
            
            important_dates.append({
                "date": new_date,
                "event": new_event,
                "type": event_type
            })
            print("Date added successfully!")
            
        elif choice == '2':
            # View all dates
            if not important_dates:
                print("No dates added yet!")
            else:
                print("\nYour Important Dates:")
                for i, date_item in enumerate(important_dates, 1):
                    print(f"{i}. {date_item['date']} - {date_item['event']} ({date_item['type']})")
                    
        elif choice == '3':
            # Check today's events (simplified)
            check_date = input("Enter date to check (YYYY-MM-DD): ")
            found_events = []
            
            for date_item in important_dates:
                if date_item['date'] == check_date:
                    found_events.append(date_item)
            
            if found_events:
                print(f"\nEvents on {check_date}:")
                for event in found_events:
                    print(f"- {event['event']} ({event['type']})")
            else:
                print(f"No events found on {check_date}")
                
        elif choice == '4':
            print("Goodbye! Don't forget your important dates!")
            break
            
        else:
            print("Invalid choice! Please try again.")

# Run the date reminder
date_reminder()