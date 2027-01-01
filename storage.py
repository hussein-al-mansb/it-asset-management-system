import json
from devices import Device
def save_devices(devices):
    data = []
   
    for D in devices:
        res = D.to_dict()
        data.append(res)
        
        
    with open("devices.json", "w") as file:
        json.dump(data, file, indent=4)

def load_devices():
    try:
        with open("devices.json", "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        return []

    devices = []

    for D in data:
        new_device = Device(
            D["name"],
            D["ip"],
            D["device_type"],
            D["status"]
        )

        devices.append(new_device)

    return devices