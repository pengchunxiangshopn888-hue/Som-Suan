import random

# -----------------------------
# ฐานข้อมูลอาหาร
# -----------------------------
foods = {
"ข้าวมันไก่": 590,
"ข้าวขาหมู": 690,
"ผัดไทยกุ้งสด": 545,
"ข้าวผัดกะเพราไก่ไข่ดาว": 630,
"ข้าวผัดหมู": 550,
"แกงเขียวหวานไก่": 240,
"ต้มยำกุ้งน้ำใส": 65,
"ต้มข่าไก่": 210,
"ส้มตำไทย": 55,
"ลาบหมู": 130,
"น้ำตกหมู": 165,
"ไก่ย่าง": 165,
"ยำวุ้นเส้น": 120,
"แกงส้มชะอมกุ้ง": 270,
"พะแนงหมู": 230,
"ข้าวซอยไก่": 540,
"ผัดผักบุ้งไฟแดง": 210,
"ผัดคะน้าหมูกรอบ": 420,
"ไข่เจียวหมูสับ": 250,
"ไข่ดาว": 160,
"ไข่ต้ม": 75,
"ไข่ตุ๋น": 100,
"หมูปิ้ง": 125,
"ไก่ทอด": 250,
"ข้าวคลุกกะปิ": 410,
"ข้าวหมูแดง": 540,
"ข้าวหมูกรอบ": 600,
"ก๋วยเตี๋ยวเรือ": 320,
"เย็นตาโฟ": 290,
"ก๋วยเตี๋ยวต้มยำ": 350,
"ราดหน้าหมู": 400,
"ผัดซีอิ๊วหมู": 670,
"ราเมนซุปกระดูกหมู": 600
}

# -----------------------------
# ฐานข้อมูลเครื่องดื่ม
# -----------------------------
drinks = {
"ชานมไข่มุก": {"ml": 250, "kcal": 300},
"กาแฟ": {"ml": 200, "kcal": 5},
"กาแฟเย็น": {"ml": 250, "kcal": 120},
"ชาไทย": {"ml": 250, "kcal": 200},
"ชาเขียว": {"ml": 250, "kcal": 180},
"น้ำอัดลม": {"ml": 325, "kcal": 140},
"น้ำผลไม้": {"ml": 250, "kcal": 120},
"สมูทตี้": {"ml": 300, "kcal": 180},
"นมสด": {"ml": 250, "kcal": 150},
"โกโก้": {"ml": 250, "kcal": 200}
}

food_log = []
drink_log = []

recommended_kcal = 0
recommended_water = 0

# -----------------------------
# BMI
# -----------------------------
def calculate_bmi():

    global recommended_kcal, recommended_water

    print("\n===== กรอกข้อมูลสุขภาพ =====")

    weight = float(input("น้ำหนัก (kg): "))
    height = float(input("ส่วนสูง (cm): "))
    age = int(input("อายุ: "))

    h = height / 100
    bmi = weight / (h*h)

    bmr = 10*weight + 6.25*height - 5*age + 5

    recommended_kcal = int(bmr * 1.2)
    recommended_water = weight * 30

    if bmi < 18.5:
        status = "ผอม"
    elif bmi < 23:
        status = "ปกติ"
    elif bmi < 25:
        status = "น้ำหนักเกิน"
    elif bmi < 30:
        status = "อ้วน"
    else:
        status = "อ้วนมาก"

    print("\n========== ข้อมูลของคุณ ==========")
    print("อายุ :", age, "ปี")
    print("น้ำหนัก :", weight, "kg")
    print("ส่วนสูง :", height, "cm")

    print("\n========== ผลลัพธ์ ==========")
    print("BMI =", round(bmi,2), "(",status,")")
    print("ควรกิน", recommended_kcal, "kcal ต่อวัน")
    print("ควรดื่มน้ำ", recommended_water, "ml ต่อวัน")


# -----------------------------
# ดูเมนู
# -----------------------------
def show_menu():

    print("\n========== เมนูอาหาร ==========")
    for food, kcal in foods.items():
        print(food, "-", kcal, "kcal")

    print("\n======= เมนูเครื่องดื่ม =======")
    for drink, data in drinks.items():
        print(drink, "-", data["kcal"], "kcal |", data["ml"], "ml")


# -----------------------------
# ค้นหาเมนู
# -----------------------------
def search_menu():

    print("\n==============================")
    print("        ค้นหาเมนู")
    print("==============================")

    name = input("พิมพ์ชื่ออาหารหรือเครื่องดื่ม: ")

    if name in foods:

        kcal = foods[name]
        food_log.append((name, kcal))

        print("\n------ ผลการค้นหา ------")
        print("อาหาร :", name)
        print("พลังงาน :", kcal, "kcal")
        print("สถานะ : เพิ่มในการคำนวณแล้ว")

    elif name in drinks:

        kcal = drinks[name]["kcal"]
        ml = drinks[name]["ml"]

        drink_log.append({
        "name": name,
        "kcal": kcal,
        "ml": ml
        })

        print("\n------ ผลการค้นหา ------")
        print("เครื่องดื่ม :", name)
        print("พลังงาน :", kcal, "kcal")
        print("ปริมาณน้ำ :", ml, "ml")
        print("สถานะ : เพิ่มในการคำนวณแล้ว")

    else:
        print("\n❌ ไม่พบเมนูนี้")


# -----------------------------
# สุ่มเมนู
# -----------------------------
def random_menu():

    print("\n==============================")
    print("          สุ่มเมนู")
    print("==============================")

    print("1 สุ่มอาหาร")
    print("2 สุ่มเครื่องดื่ม")
    print("3 สุ่มอาหาร + เครื่องดื่ม")

    choice = input("เลือก: ")

    if choice == "1":

        food = random.choice(list(foods.keys()))
        kcal = foods[food]

        food_log.append((food, kcal))

        print("\n🎲 สุ่มได้อาหาร")
        print("อาหาร :", food)
        print("พลังงาน :", kcal, "kcal")

    elif choice == "2":

        drink = random.choice(list(drinks.keys()))
        kcal = drinks[drink]["kcal"]
        ml = drinks[drink]["ml"]

        drink_log.append({
        "name": drink,
        "kcal": kcal,
        "ml": ml
        })

        print("\n🎲 สุ่มได้เครื่องดื่ม")
        print("เครื่องดื่ม :", drink)
        print("พลังงาน :", kcal, "kcal")
        print("ปริมาณ :", ml, "ml")

    elif choice == "3":

        food = random.choice(list(foods.keys()))
        drink = random.choice(list(drinks.keys()))

        food_kcal = foods[food]
        drink_kcal = drinks[drink]["kcal"]
        drink_ml = drinks[drink]["ml"]

        food_log.append((food, food_kcal))

        drink_log.append({
        "name": drink,
        "kcal": drink_kcal,
        "ml": drink_ml
        })

        print("\n🎲 สุ่มได้ชุดเมนู")
        print("อาหาร :", food, "-", food_kcal, "kcal")
        print("เครื่องดื่ม :", drink, "-", drink_kcal, "kcal |", drink_ml, "ml")


# -----------------------------
# เพิ่มเมนู
# -----------------------------
def add_menu():

    print("\n==============================")
    print("        เพิ่มเมนูใหม่")
    print("==============================")

    print("1 เพิ่มอาหาร")
    print("2 เพิ่มเครื่องดื่ม")

    choice = input("เลือก: ")

    name = input("ชื่อเมนู: ")
    kcal = int(input("พลังงาน (kcal): "))

    if choice == "1":

        foods[name] = kcal
        food_log.append((name, kcal))

        print("\n✅ เพิ่มอาหารสำเร็จ")
        print("อาหาร :", name)
        print("พลังงาน :", kcal, "kcal")

    elif choice == "2":

        ml = int(input("ปริมาณน้ำ (ml): "))

        drinks[name] = {"ml": ml, "kcal": kcal}

        drink_log.append({
        "name": name,
        "kcal": kcal,
        "ml": ml
        })

        print("\n✅ เพิ่มเครื่องดื่มสำเร็จ")
        print("เครื่องดื่ม :", name)
        print("พลังงาน :", kcal, "kcal")
        print("ปริมาณ :", ml, "ml")


# -----------------------------
# สรุป
# -----------------------------
def summary():

    total_food = sum(x[1] for x in food_log)
    total_drink = sum(d["kcal"] for d in drink_log)
    total_ml = sum(d["ml"] for d in drink_log)

    total_kcal = total_food + total_drink

    print("\n==============================")
    print("        สรุปการกินวันนี้")
    print("==============================")

    print("\nอาหารที่กิน")
    for f in food_log:
        print("-", f[0], ":", f[1], "kcal")

    print("\nเครื่องดื่มที่ดื่ม")
    for d in drink_log:
        print("-", d["name"], ":", d["kcal"], "kcal |", d["ml"], "ml")

    print("\n------------------------------")
    print("พลังงานรวม :", total_kcal, "kcal")
    print("น้ำรวม :", total_ml, "ml")
    print("------------------------------")

    print("ยังขาดพลังงาน :", recommended_kcal - total_kcal, "kcal")
    print("ยังขาดน้ำ :", recommended_water - total_ml, "ml")


# -----------------------------
# เมนูหลัก
# -----------------------------
while True:

    print("\n==============================")
    print("        Som Suan System")
    print("==============================")

    print("1 คำนวณ BMI")
    print("2 ดูเมนูอาหารและเครื่องดื่ม")
    print("3 ค้นหาเมนู")
    print("4 สุ่มเมนู")
    print("5 เพิ่มเมนู")
    print("6 สรุปการกินวันนี้")
    print("7 ออกจากโปรแกรม")

    choice = input("เลือกเมนู: ")

    if choice == "1":
        calculate_bmi()

    elif choice == "2":
        show_menu()

    elif choice == "3":
        search_menu()

    elif choice == "4":
        random_menu()

    elif choice == "5":
        add_menu()

    elif choice == "6":
        summary()

    elif choice == "7":
        print("ออกจากโปรแกรมแล้ว")
        break
