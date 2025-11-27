class CSPScheduler:
    def __init__(self, places, total_hours=8):
        self.places = places
        self.total_hours = total_hours
        self.schedule = {"Morning": None, "Afternoon": None, "Evening": None}

    def is_valid(self, place, used, hours_used):
        if place["name"] in used:
            return False

        if hours_used + place["time"] > self.total_hours:
            return False

        return True

    def backtrack(self, slots, used, hours_used, idx=0):
        if idx == len(slots):
            return True

        slot = slots[idx]

        for place in self.places:
            if self.is_valid(place, used, hours_used):
                self.schedule[slot] = place["name"]
                used.add(place["name"])

                if self.backtrack(slots, used, hours_used + place["time"], idx+1):
                    return True

                used.remove(place["name"])
                self.schedule[slot] = None

        return False

    def generate_schedule(self):
        slots = ["Morning", "Afternoon", "Evening"]
        self.backtrack(slots, set(), 0)
        return self.schedule
