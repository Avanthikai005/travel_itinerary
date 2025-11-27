import json

class Recommender:
    def __init__(self, dataset_path="data/places.json"):
        with open(dataset_path, "r") as f:
            self.places = json.load(f)

    def recommend(self, interests, max_cost):
        scored = []

        for p in self.places:
            interest_match = 1 if p["type"] in interests else 0
            cost_fit = 1 if p["cost"] <= max_cost else 0

            score = (0.6 * interest_match) + (0.4 * cost_fit)
            scored.append((p, score))

        scored.sort(key=lambda x: x[1], reverse=True)
        return [item[0] for item in scored if item[1] > 0]
