class Device:
    def __init__(self, brand, model):
        self._brand = brand    
        self._model = model

    def device_info(self):
        return f"{self._brand} {self._model}"


class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model) 
        self.__os = os         
        self.__storage = storage

    def get_storage(self):
        return f"Storage: {self.__storage}GB"

    def upgrade_storage(self, new_storage):
        if new_storage > self.__storage:
            self.__storage = new_storage
            return f"✅ Upgraded to {self.__storage}GB"
        return "❌ Cannot downgrade storage."

    def use(self):
        return f"Using {self._brand} {self._model} with {self.__os} OS"


phone1 = Smartphone("Apple", "iPhone 15", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", 512)

print(phone1.device_info())        
print(phone1.get_storage())        
print(phone1.upgrade_storage(512)) 
print(phone1.use())               
