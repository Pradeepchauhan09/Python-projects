import random
class Headline_generator:
    def __init__(self):
        self.subjects = [
            "Government", "Scientists", "Aliens", "A local man",
            "Tech company", "Doctors", "Politicians"
        ]

        self.actions = [
            "reveals", "confirms", "denies", "warns about",
            "announces", "discovers"
        ]

        self.objects = [
            "secret technology", "hidden truth", "dangerous experiment",
            "shocking result", "unknown virus", "time travel"
        ]

        self.extras = [
            "overnight", "during lockdown", "according to sources",
            "without any proof", "experts are shocked"
        ]

    def generator(self):
        return  (f"{random.choice(self.subjects)} {random.choice(self.actions)}"
               f" {random.choice(self.objects)} {random.choice(self.extras)}.")

headline=Headline_generator()
while True:
    want=input("Want a fake headline y/n").lower()
    if want!='n':
        print(headline.generator())
    else:
        break



