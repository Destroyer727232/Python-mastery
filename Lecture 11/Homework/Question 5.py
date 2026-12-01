class Instrument:
    def __init__(self):
        pass

    def play():
        print("Playing an instrument")

class Guitar(Instrument):
    def __init__(self):
        super.__init__()

    def play():
        print("Strumming the guitar")

class Drum(Instrument):
    def __init__(self):
        super.__init__()

    def play():
        print("Beating the drum")

class Band:
    def __init__(self):
        pass

    def introduce(self,*members):
        for i in range(len(members)):
            print(f"Member: {members}")

guitar1 = Guitar
band1 = Band
guitar1.play()
band1.introduce("Hemanth","Bhuvaan")