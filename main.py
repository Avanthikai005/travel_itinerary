from modules.recommender import Recommender
from modules.csp_scheduler import CSPScheduler
from modules.search_route import SearchRoute

def main():
    print("\n=== AI TRAVEL ITINERARY SYSTEM ===\n")

    interests = input("Enter interests (comma separated): ").split(",")
    interests = [i.strip() for i in interests]

    max_cost = int(input("Enter maximum cost per attraction: "))

    # Step 1 — Recommendations
    rec = Recommender()
    recommended = rec.recommend(interests, max_cost)

    print("\nRecommended Places:")
    for place in recommended:
        print("-", place["name"])

    # Step 2 — CSP Scheduling
    csp = CSPScheduler(recommended)
    schedule = csp.generate_schedule()

    print("\nGenerated Schedule:")
    for slot, activity in schedule.items():
        print(f"{slot}: {activity}")

    # Step 3 — Search for best route
    if len(recommended) >= 2:
        start = recommended[0]["name"]
        end = recommended[1]["name"]

        search = SearchRoute(recommended)
        route, dist = search.ucs(start, end)

        print("\nOptimal Route:")
        print(" → ".join(route))
        print("Total Distance:", dist)

if __name__ == "__main__":
    main()
