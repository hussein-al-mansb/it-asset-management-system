# IT Asset Management System

from devices import Device
from storage import save_devices, load_devices

devices = load_devices()

while True:
    print("===== IT Asset Management System =====")
    print("1. Add device")
    print("2. View devices")
    print("3. Search device")
    print("4. Update device")
    print("5. Delete device")
    print("6. Generate report")
    print("7. Exit")
    try:
        Enter = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid choice, please enter a number")
        continue

    if Enter == 1:
        print("Add device")
        name = (input("What is the name of the device? "))
        ip = (input("What is the IP of the device? "))
        type = (input("What is the type of the device "))
        status = (input("What is the status of the device "))

        new_device = Device(name, ip, type, status)
        devices.append(new_device)
        save_devices(devices)

        print("device added successfully")

    elif Enter == 2:
        if len(devices) == 0:
            print("No devices found")
        else:
            for D in devices:
                D.show_info()
                print("------------------------")

    elif Enter == 3:
        found = False
        n_d = input("Enter the name of the device you'r looking for: ")

        for S in devices:
            if S.name == n_d:
                S.show_info()
                found = True
                break

        if not found:
            print("Device not found")

    elif Enter == 4:
        up = input("What is the name of the device you want to update? ")
        found = False

        for U in devices:
            if U.name == up:
                found = True
                print("1. IP")
                print("2. Device Type")
                print("3. Status")
                try:
                    ch = int(input("What do you want to change in this device? pick a number "))
                except ValueError:
                 print("Invalid choice, please enter a number")
                 break
                if ch == 1:
                    nram = (input("What is the new IP? "))
                    U.ip = nram
                    save_devices(devices)

                    print("Device updated successfully")

                elif ch == 2:
                    ntype = (input("what is the new type? "))
                    U.device_type = ntype
                    save_devices(devices)

                    print("Device updated successfully")

                elif ch == 3:
                    nstatus = (input("Enter the new status: "))
                    U.status = nstatus
                    save_devices(devices)

                    print("Device updated successfully")

                else:
                    print("wrong enttiring")
                break
        if not found:
                    print("Device not found")

    elif Enter == 5:
        dn = input("What is the name of the device you want to remove? ")
        found = False
        for D in devices:
            if D.name == dn:
                devices.remove(D)
                save_devices(devices)

                print("Device deleted successfully")
                found = True
                break
        if not found:
                print("Device not found")
    elif Enter == 6:
        total = len(devices)
        online = 0
        offline = 0
        for D in devices:
            if D.status.lower() == "online":
                online += 1
            elif D.status.lower() == "offline":
                offline += 1

        print("===== Device Report =====")
        print(f"Total devices: {total}")
        print(f"online devices: {online}")
        print(f"Offline devices {offline}")
        print("=============================")

    elif Enter == 7:
        print("Goodbye")
        break

    else:
        print("Invalid choice, please try again")


