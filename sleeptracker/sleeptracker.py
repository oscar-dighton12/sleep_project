import csv 
from datetime import datetime,date
def sleep_data():
    today=date.today()
    sleeptime=input("enter the time you went to sleep: (hh:mm)")
    waketime=input("enter the time you woke up? (hh:mm)")
    fmt = "%H:%M"
    sleep_time = datetime.strptime(sleeptime, fmt)
    wake_time = datetime.strptime(waketime, fmt)
    duration=wake_time-sleep_time
    print(duration)
    with open("sleep_data.csv","a") as f:
        f.write(f"{today},{duration}\n")
    input("\nPress Enter to return to the menu")

def read_data():
    with open("sleep_data.csv","r") as file:
        data_reader=csv.reader(file)
        for row in data_reader:
            print(row)
        input("Press Enter to return to the menu")
def main():
    while True:
        print("1. to enter new data")
        print("2. to read data")
        print("3. to return to desktop")
        choice=input("enter choice: ")
        if choice == "1":
            sleep_data()
        elif choice == "2":
            read_data()
        elif choice == "3":
            print("see you tomorrow")
            break
        else:
            print("error")
if __name__ == "__main__":
    main()