from Tax import Tax

class Department:
    def __init__(self):
        self.staffs = []

    def addStaff(self, staff):
        self.staffs.append(staff)

    # รายได้รวม (ต่อปี)
    def totalIncome(self):
        total = 0
        for staff in self.staffs:
            total += staff.yearIncome()
        return total

    # รายได้เฉลี่ย (ต่อปี)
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
        print("Name\t\tAnnual Income\t\tTax")
        print("-" * 50)

        for staff in self.staffs:
            income = staff.yearIncome()
            tax = Tax.calculateTax(income)
            print(f"{staff.name}\t\t{income:,.2f}\t\t{tax:,.2f}")

        print("-" * 50)
        print(f"Total Income   : {self.totalIncome():,.2f}")
        print(f"Average Income : {self.averageIncome():,.2f}")
        print(f"Total Tax      : {self.totalTax():,.2f}")
        print(f"Average Tax    : {self.averageTax():,.2f}")
