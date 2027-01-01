class Device:
    def __init__(self, name, ip, device_type, status):
        self.name = name
        self.ip = ip
        self.device_type = device_type
        self.status = status

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"IP: {self.ip}")
        print(f"Type: {self.device_type}")
        print(f"Status: {self.status}")


    def to_dict(self):
        data = {
           "name" : self.name,
            "ip" : self.ip,
            "device_type" : self.device_type,
            "status" : self.status
              }   
        return data