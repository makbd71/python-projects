class Letter:
    def __init__(self, name):
        self.name = name

    def requested_letter(self):
        return f"Dear {self.name},\nYou are invited to my birthday this Saturday.\nHope you can make it!\nAngela"

    def save(self):
        with open(f"letter_for_{self.name}.txt", "w", encoding="utf-8") as file:
            file.write(self.requested_letter())

invited_names = ["Aang","Zuko","Appa","Katara","Sokka","Momo","Uncle Iroh","Toph"]

for i in invited_names:
    letter_requested = Letter(i)
    letter_requested.save()
