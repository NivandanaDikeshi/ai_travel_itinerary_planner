from destination import Destination
from itinerary_manager import ItineraryManager
from ai_travel_assistant import AITravelAssistant

def main():
    manager = ItineraryManager()
    ai = AITravelAssistant()
    manager.load_from_file()

    while True:
        print("\n---🌍 AI Travel Itinerary Planner ---")
        print("1. 📍 Add Destination")
        print("2. 🗑️  Remove Destination")
        print("3. ✏️  Update Destination")
        print("4. 👀 View All Destinations")
        print("5. 🔍 Search Destination")
        print("6. 🤖 AI Travel Assistance")
        print("7. 💾 Save Itinerary")
        print("8. 📂 Load Itinerary")
        print("9. 🔄 Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            city = input("City: ")
            country = input("Country: ")
            start = input("Start Date (YYYY-MM-DD): ")
            end = input("End Date (YYYY-MM-DD): ")
            budget = float(input("Budget: "))
            activities = input("Activities (comma-separated): ").split(',')
            destination = Destination(city, country, start, end, budget, [a.strip() for a in activities])
            manager.add_destination(destination)

        elif choice == '2':
            city = input("Enter city to remove: ")
            manager.remove_destination(city)

        elif choice == '3':
            city = input("Enter city to update: ")
            print("Leave blank to keep unchanged.")
            country = input("New Country: ") or None
            start = input("New Start Date: ") or None
            end = input("New End Date: ") or None
            budget = input("New Budget: ")
            budget = float(budget) if budget else None
            acts = input("New Activities (comma-separated): ")
            acts = [a.strip() for a in acts.split(',')] if acts else None
            update_data = {k: v for k, v in [('country', country), ('start_date', start), ('end_date', end), ('budget', budget), ('activities', acts)] if v is not None}
            success = manager.update_destination(city, **update_data)
            if not success:
                print("Destination not found.")

        elif choice == '4':
            print(manager.view_all_destinations())

        elif choice == '5':
            keyword = input("Search keyword: ")
            results = manager.search_destination(keyword)
            for d in results:
                print(d)

        elif choice == '6':
            city = input("Enter city for itinerary: ")
            matches = [d for d in manager.destinations if d.city.lower() == city.lower()]
            if matches:
                itinerary = ai.generate_itinerary(matches[0])
                tips = ai.generate_budget_tips(matches[0])
                print("\n--- AI Itinerary ---\n", itinerary)
                print("\n--- Budget Tips ---\n", tips)
            else:
                print("Destination not found.")

        elif choice == '7':
            manager.save_to_file()
            print("Saved.")

        elif choice == '8':
            manager.load_from_file()
            print("Loaded.")

        elif choice == '9':
            manager.save_to_file()
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()