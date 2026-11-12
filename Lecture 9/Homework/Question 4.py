class Printer:
    def __init__(self, brand):
        self.brand = brand
        

    def print_document(self, pages):
        print(f"Printing {pages} pages")
        self.pages_printed = self.pages_printed + pages

class Scanner:
    def __init__(self, brand, resolution):
        self.brand = brand
        self.resolution = resolution

    def scan_document(self):
        print("Scanned one document")
        self.scans_done = self.scans_done + 1

class AllInOne(Printer, Scanner):
    def __init__(self, brand, resolution):
        Printer.__init__(self, brand)
        self.pages_printed = 0
        Scanner.__init__(self, brand, resolution)
        self.scans_done = 0

    def report(self):
        print(f"{self.brand} printed {self.pages_printed} in total")
        print(f"{self.scans_done} scans done at {self.resolution} dpi")

deskmate = AllInOne("HP", 1200)
deskmate.print_document(5)
deskmate.scan_document()
deskmate.scan_document()
deskmate.print_document(2)
deskmate.report()