num = input("Enter a Mobile Number: ")
sim = ""

if len(num) != 11:
    print("Invalid Mobile Number! ")
elif num[0:2] != "09":
    print("Invalid Mobile Number! ")
else:
    if num[2:4] in ["13", "14", "20", "21", "28", "29", "30"]: sim = "Smart"
    elif num[2:4] in ["09", "10", "0911", "0912", "18", "19"]: sim = "TNT"
    elif num[2:4] in ["22", "23", "32", "33"]: sim = "Sun"
    elif num[2:4] in ["15", "16", "17", "25", "26", "27"]: sim = "Globe"
    elif num[2:4] in ["03", "04", "05", "06", "07"]: sim = "TM"
    elif num[2:4] in ["01", "02", "24"]: sim = "Red"
    elif num[2:4] in ["91", "92", "93", "94", "95", "96", "97", "98"]: sim = "Dito"
    else: print("Couldn't find network")

print(f"The network is: {sim}")

