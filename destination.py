class Destination:
    def __init__(self, city, country, start_date, end_date, budget, activities):
        self.city = city
        self.country = country
        self.start_date = start_date
        self.end_date = end_date
        self.budget = float(budget)
        self.activities = activities

    def update_details(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def __str__(self):
        return f"{self.city}, {self.country} | {self.start_date} to {self.end_date} | ${self.budget} | {', '.join(self.activities)}"

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        return Destination(**data)