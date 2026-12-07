
class شکل:
    def مساحت(self):
        pass

    def محیط(self):
        pass


class دایره(شکل):
    def __init__(self, شعاع):
        self.شعاع = شعاع

    def مساحت(self):
        return 3.14 * self.شعاع * self.شعاع

    def محیط(self):
        return 2 * 3.14 * self.شعاع

    def رسم(self):
        for y in range(-self.شعاع, self.شعاع + 1):
            for x in range(-self.شعاع, self.شعاع + 1):
                if x*x + y*y <= self.شعاع*self.شعاع:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()


class مستطیل(شکل):
    def __init__(self, طول, عرض):
        self.طول = طول
        self.عرض = عرض

    def مساحت(self):
        return self.طول * self.عرض

    def محیط(self):
        return 2 * (self.طول + self.عرض)

    def رسم(self):
        for i in range(self.عرض):
            for j in range(self.طول):
                print("*", end=" ")
            print()


class مثلث(شکل):
    def __init__(self, ضلع):
        self.ضلع = ضلع

    def مساحت(self):
        return 0.433 * self.ضلع * self.ضلع

    def محیط(self):
        return 3 * self.ضلع

    def رسم(self):
        for i in range(1, self.ضلع + 1):
            print("* " * i)


con = True

while con:

    print("رسم شکل هندسی")
    print("1.دایره")
    print("2.مستطیل")
    print("3.مثلث")

    sec = input("شکل مورد نظر را انتخاب کن: ")

    if sec == "1":
        شعاع = int(input("شعاع دایره: "))
        شکل_انتخابی = دایره(شعاع)

    elif sec == "2":
        طول = int(input("طول مستطیل: "))
        عرض = int(input("عرض مستطیل: "))

        while طول == عرض:
            print("طول و عرض نمیتوانند برابر باشند! چون مربع میشود.")
            طول = int(input("طول مستطیل: "))
            عرض = int(input("عرض مستطیل: "))

        شکل_انتخابی = مستطیل(طول, عرض)

    elif sec == "3":
        ضلع = int(input("ضلع مثلث: "))
        شکل_انتخابی = مثلث(ضلع)

    else:
        print("انتخاب اشتباه است!")
        continue

    print("شکل شما:")
    شکل_انتخابی.رسم()

    print("مساحت:", شکل_انتخابی.مساحت())
    print("محیط:", شکل_انتخابی.محیط())

    while True:
        پاسخ = input("میخواهی دوباره شکل بسازی؟ (بله/خیر): ")

        if پاسخ == "بله":
            break

        elif پاسخ == "خیر":
            con = False
            break

        else:
            print("نمیشود! فقط بله یا خیر وارد کن.")


