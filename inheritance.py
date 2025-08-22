### Inheritance ###

class mobilephone():
    def __init__(self,brand,model,number):
        self.brand = brand
        self.model = model
        self.number=number
    def make_call(self,):
        print(f"calling {self.number } from {self.brand} {self.model}")
    def send_message(self):
        print(f"sending message from {self.brand}")
class smartphone(mobilephone):
    def browsing(self):
        print(f"you are browsing.....from {self.brand}")
    def app(self):
        print(f" using app on {self.brand}")
phone = smartphone('redmi12','12',7396405)
phone.browsing()
phone.app()
phone.make_call()

    

