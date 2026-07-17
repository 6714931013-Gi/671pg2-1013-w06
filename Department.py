from Tax import Tax

class Department:
    def __init__(self):
        self.staffs = []

    def addStaff(self, staff):
        self.staffs.append(staff)

    # รายได้รวมต่อปี
    def totalIncome(self):
        total = 0
        for staff in self.staffs:
            total += staff.yearIncome()
        return total

    # รายได้เฉลี่ยต่อปี
    def averageIncome(self):
        if len(self.staffs) == 0:
            return 0
        return self.totalIncome() / len(self.staffs)

    # ภาษีรวม
    def totalTax(self):
        total = 0
        for staff in self.staffs:
            total += Tax.calculateTax(staff.yearIncome())
        return total

    # ภาษีเฉลี่ย
    def averageTax(self):
        if len(self.staffs) == 0:
            return 0
        return self.totalTax() / len(self.staffs)

    # แสดงผล
    def displayResults(self):
        for staff in self.staffs:
            print(f"{staff.name} - Annual Income: {staff.yearIncome():,.2f} Baht - Tax to Pay: {Tax.calculateTax(staff.yearIncome()):,.2f} Baht")

        print("-" * 80)
        print(f"Total Income   : {self.totalIncome():,.2f} Baht")
        print(f"Average Income : {self.averageIncome():,.2f} Baht")
        print(f"Total Tax      : {self.totalTax():,.2f} Baht")
        print(f"Average Tax    : {self.averageTax():,.2f} Baht")
