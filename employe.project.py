employees = []
import csv


def add_employee(**kwargs):
    name = input("نام و نام خانوادگی : ")

    try:
        height = float(input(" قد: "))
        weight = float(input(" وزن: "))
        age = int(input(" سن: "))
    except ValueError:
        print("باید عدد وارد کنید")
        return "مقدار اشتباه وارد شد"                                      #afzoodane data

    employee = { "name" : name,
                "height" : height,
                "weight" : weight,
                "age" : age}
    employees.append(employee)
    return employees
##########################################################################
def save_to_file():
    filename = input(" نام فایل: ")
    with open(f"{filename}.csv", "a", newline = "", encoding="utf-8") as csvfile:
        fieldnames = [i for i in employees[0].keys()]
        writer = csv.DictWriter(csvfile, fieldnames)                              #save kardane file
        writer.writeheader()
        for employee in employees:
            writer.writerow(employee)
        

#########################################################################
def minimum_height():
    if len(employees) == 0:
        print("داده‌ای وجود ندارد.")
    else:
        minimum = employees[0]["height"]
        minimum_name = employees[0]["name"]                        #min_ghad
        for employee in employees:
            if employee["height"] < minimum:
                minimum = employee["height"]
                minimum_name = employee["name"]
        print(f"نام کوتاه‌ترین کارمند = {minimum_name}")


#############################################################################
def maximum_height():
    if len(employees) == 0:
        print("داده‌ای وجود ندارد.")
    else:
        maximum = employees[0]["height"]
        maximum_name = employees[0]["name"]                                 #max_ghad
        for employee in employees:
            if employee["height"] > maximum:
                maximum = employee["height"]
                maximum_name = employee["name"]
        print(f"نام بلندترین کارمند = {maximum_name}")


##############################################################################
        

def average_height():
    if len(employees) == 0:
        print("داده‌ای وجود ندارد.")
    else:                                                         #miangin ghad
        result = 0
        for employee in employees:
            result += employee["height"]
            ave = result / len(employees)
        return ave

#################################################################################

def minimum_weight():
        if len(employees) == 0:
            print("داده‌ای وجود ندارد.")
        else:
            minimum = employees[0]["weight"]
            minimum_name = employees[0]["name"]                         #min_vazn
            for employee in employees:
                if employee["weight"] < minimum:
                    minimum = employee["weight"]
                    minimum_name = employee["name"]
            print(f"نام کم‌وزن‌ترین کارمند = {minimum_name}")

#################################################################################
def maximum_weight():
    if len(employees) == 0:
        print("داده‌ای وجود ندارد.")
    else:
        maximum = employees[0]["weight"]
        maximum_name = employees[0]["name"]
        for employee in employees:                                     #max_vazn
            if employee["weight"] > maximum:
                maximum = employee["weight"]
                maximum_name = employee["name"]
        print(f"نام سنگین‌ترین کارمند = {maximum_name}")

###################################################################################

def average_weight():
    if len(employees) == 0:
        print("داده‌ای وجود ندارد.")
    else:
        result = 0
        for employee in employees:
            result += employee["weight"]                                     #miangin vazn
            ave = result / len(employees)
        return ave


####################################################################################


def statistics():
    if len(employees) == 0:
        print("داده‌ای وجود ندارد.")
    else:
        heights = []
        weights = []

        for employee in employees:
            heights.append(employee["height"])
            weights.append(employee["weight"])

        average_height = sum(heights) / len(heights)     #miangine ghad
        average_weight = sum(weights) / len(weights)     #miangine vazn

        variance_height = 0

        for x in heights:
            variance_height += (x - average_height) ** 2
                                                                      #variance ghad
        variance_height = variance_height / len(heights)

        variance_weight = 0

        for x in weights:
            variance_weight += (x - average_weight) ** 2
                                                                        #variance vazn
        variance_weight = variance_weight / len(weights)


        STD_height = variance_height ** 0.5                  #enheraf meyar ghad
        STD_weight = variance_weight ** 0.5                  #enheraf meyar vazn
        
        print("میانگین قد:", average_height)
        print("میانگین وزن:", average_weight)
        print("واریانس قد:", variance_height)
        print("واریانس وزن:", variance_weight)
        print("انحراف معیار قد:", STD_height)
        print("انحراف معیار وزن:", STD_weight)
#############################################################################################
    

# print(40 * "*")
# print("به برنامه خوش آمدید")
# print("1. افزودن کارمند")
# print("2. ذخیره فایل")
# print("3. کمترین قد")
# print("4. بیشترین قد")
# print("5. میانگین قد")
# print("6. کمترین وزن")
# print("7. بیشترین وزن")
# print("8. میانگین وزن")
# print("9. آمار")
# print("0. خروج")
# while True:
#     try:
#         choice = int(input("لطفا 1 تا 10 یا 0 را انتخاب کنید"))
#     except ValueError:
#         print("عدد وارد کنید!")
#         continue
#     if choice == 1:
#         add_employee()
#     elif choice == 2:
#         save_to_file()
#     elif choice == 3:
#         minimum_height()
#     elif choice == 4:
#         maximum_height()
#     elif choice == 5:
#        print(average_height())
#     elif choice == 6:
#         minimum_weight()
#     elif choice == 7:
#         maximum_weight()
#     elif choice == 8:
#         print(average_weight())
#     elif choice == 9:
#         print(statistics())
#     elif choice == 0 :
#         break
# print("لیست کارمندان:", employees)
        

################################################################################3

import tkinter as tk
from tkinter import messagebox

employees = []
FONT = ("Tahoma", 12)
TITLE_FONT = ("Tahoma", 16, "bold")


def add_employee():
    name = entry_name.get()

    try:
        height = float(entry_height.get())
        weight = float(entry_weight.get())
        age = int(entry_age.get())
    except ValueError:
        messagebox.showerror("خطا", "عدد درست وارد کنید.")
        return

    employee = {
        "name": name,
        "height": height,
        "weight": weight,
        "age": age
    }

    employees.append(employee)

    messagebox.showinfo("موفق", "کارمند اضافه شد.")
                                                                       #afzoodane data
    entry_name.delete(0, tk.END)
    entry_height.delete(0, tk.END)
    entry_weight.delete(0, tk.END)
    entry_age.delete(0, tk.END)

######################################################################

def show_result(function):
    result.delete("1.0", tk.END)
                                                                       #namayeshe natije
    if len(employees) == 0:
        result.insert(tk.END, "داده‌ای وجود ندارد.")
        return

    function()

#########################################################################

def min_height_gui():
    result.delete("1.0", tk.END)
                                                                      #min ghad
    if len(employees) == 0:
        result.insert(tk.END, "داده‌ای وجود ندارد.")
        return

    minimum = employees[0]["height"]
    minimum_name = employees[0]["name"]

    for employee in employees:
        if employee["height"] < minimum:
            minimum = employee["height"]
            minimum_name = employee["name"]

    result.insert(tk.END, "کوتاه‌ترین کارمند: " + minimum_name)

################################################################################

def max_height_gui():
    result.delete("1.0", tk.END)

    if len(employees) == 0:
        result.insert(tk.END, "داده‌ای وجود ندارد.")
        return
                                                                             #max ghad
    maximum = employees[0]["height"]
    maximum_name = employees[0]["name"]

    for employee in employees:
        if employee["height"] > maximum:
            maximum = employee["height"]
            maximum_name = employee["name"]

    result.insert(tk.END, "بلندترین کارمند: " + maximum_name)

#####################################################################################

def average_height_gui():
    result.delete("1.0", tk.END)

    if len(employees) == 0:
        result.insert(tk.END, "داده‌ای وجود ندارد.")
        return
                                                                                             #miangin ghad
    result.insert(tk.END, "میانگین قد: " + str(average_height()))

#########################################################################################

def average_weight_gui():
    result.delete("1.0", tk.END)

    if len(employees) == 0:
        result.insert(tk.END, "داده‌ای وجود ندارد.")
        return
                                                                                                  #miangin vazn
    result.insert(tk.END, "میانگین وزن: " + str(average_weight()))

#######################################################################################

def statistics_gui():
    result.delete("1.0", tk.END)
                                                                                                #amar
    if len(employees) == 0:
        result.insert(tk.END, "داده‌ای وجود ندارد.")
        return

    heights = []
    weights = []

    for employee in employees:
        heights.append(employee["height"])
        weights.append(employee["weight"])

    average_height = sum(heights) / len(heights)
    average_weight = sum(weights) / len(weights)

    variance_height = sum((x - average_height) ** 2 for x in heights) / len(heights)
    variance_weight = sum((x - average_weight) ** 2 for x in weights) / len(weights)

    result.insert(tk.END, "میانگین قد: " + str(average_height) + "\n")
    result.insert(tk.END, "میانگین وزن: " + str(average_weight) + "\n")
    result.insert(tk.END, "واریانس قد: " + str(variance_height) + "\n")
    result.insert(tk.END, "واریانس وزن: " + str(variance_weight) + "\n")
    result.insert(tk.END, "انحراف معیار قد: " + str(variance_height ** 0.5) + "\n")
    result.insert(tk.END, "انحراف معیار وزن: " + str(variance_weight ** 0.5))

###################################################################################


########################################################################################


root = tk.Tk()
root.title("سامانه مدیریت کارمندان")
root.geometry("500x720")
root.option_add("*Font", FONT)

########################################################################################


tk.Label(root, text="سامانه مدیریت کارمندان",
         font=TITLE_FONT).pack(pady=10)

#########################################################################################3

tk.Label(root, text="نام").pack()
entry_name = tk.Entry(root, justify="right", font=FONT)
entry_name.pack()

########################################################################################


tk.Label(root, text="قد (سانتی‌متر)").pack()
entry_height = tk.Entry(root, justify="right", font=FONT)
entry_height.pack()

########################################################################################

tk.Label(root, text="وزن (کیلوگرم)").pack()
entry_weight = tk.Entry(root, justify="right", font=FONT)
entry_weight.pack()

#######################################################################################

tk.Label(root, text="سن").pack()
entry_age = tk.Entry(root, justify="right", font=FONT)
entry_age.pack()

#########################################################################################

tk.Button(root, text="افزودن کارمند",
          font=FONT, command=add_employee).pack(pady=10)

########################################################################################

tk.Button(root, text="کمترین قد",
          font=FONT, command=min_height_gui).pack(pady=3)

tk.Button(root, text="بیشترین قد",
          font=FONT, command=max_height_gui).pack(pady=3)

tk.Button(root, text="میانگین قد",
          font=FONT, command=average_height_gui).pack(pady=3)

tk.Button(root, text="میانگین وزن",
          font=FONT, command=average_weight_gui).pack(pady=3)

tk.Button(root, text="آمار",
          font=FONT, command=statistics_gui).pack(pady=3)

##############################################################################################

tk.Label(root, text="نتایج",
         font=("Tahoma", 12, "bold")).pack(pady=5)
result = tk.Text(root, height=10, width=50, font=FONT)
result.pack(pady=5)

##############################################################################################

tk.Button(root, text="خروج",
          font=FONT, command=root.destroy).pack(pady=10)


root.mainloop()
