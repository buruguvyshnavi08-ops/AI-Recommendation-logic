from data import recommendations
from similarity import find_match

def recommend():

    print("=" * 60)
    print("      AI RECOMMENDATION SYSTEM")
    print("=" * 60)

    while True:

        print("\nAvailable Categories\n")

        for category in recommendations:
            print("•", category)

        user = input("\nEnter your interest: ").title()

        matched = find_match(user, recommendations.keys())

        if matched:

            print("\nRecommended Items\n")

            for i, item in enumerate(recommendations[matched], 1):
                print(f"{i}. {item}")

        else:

            print("\nNo Recommendation Found.")

        again = input("\nSearch Again? (yes/no): ").lower()

        if again != "yes":
            print("\nThank You")
            break