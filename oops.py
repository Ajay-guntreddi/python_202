#  ####  oops  #####

## class


##   syntax  ###

# class person_details():
#     user_name = "ajay"
#     employee_id =1234
#     height = 5.7
#     def details(self,):
#         print("this called method 1")
#         print(self.user_name)
        
#         print(self.employee_id)
#         print(self.height)
#     def details_2(self,):
#         print("this is called method2")
# objname = person_details()
# objname.details()



# class mobiles():
#     brand_name = "samsung"
#     color = "white"
#     storage = "128gb"
#     ram = "8gb"
#     def calling(self,mobile_brand,):
#         print(f"you are calling from {mobile_brand}")
#     def camera(self,):
#         print("camera is opened")
#     def browsing(self,):
#         print("you are brosing")
# samsung = mobiles()
# samsung.calling("samsung")
# # samsung.browsing()
# apple = mobiles()
# apple.calling("apple")


class car():
    def __init__(self,bn,color,model):
        self.bn=bn
        self.color=color
        self.model=model
    def driving(self,):
        print(f"you are driving{self.bn}")
    def engine(self,):
        print("start/off",self.model)
kia = car("kia","white",2025)
kia.driving()