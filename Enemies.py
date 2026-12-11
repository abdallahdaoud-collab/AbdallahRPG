class Enemy:
    def __init__(self,description,exit1,exit2,exit3,dest1,dest2,dest3):
        self.description = description
        self.exit1 = exit1
        self.exit2 = exit2
        self.exit3 = exit3
        self.exit4 = None
        self.exit5 = None
        self.dest1 = dest1
        self.dest2 = dest2
        self.dest3 = dest3
        self.dest4 = None
        self.dest5 = None

    def enter(self):
        print(self.description)
        print(self.exit1)
        print(self.exit2)
        if self.exit3 != None:
            print(self.exit3)
        if self.exit4 != None:
            print(self.exit4)
        if self.exit5 != None:
            print(self.exit4)

    def check(self,choice):
        if choice == self.exit1:
            return self.dest1
        elif choice == self.exit2:
            return self.dest2
        elif choice == self.exit3:
            return self.dest3
        elif choice == self.exit4:
            return self.dest4
        else:
            return self