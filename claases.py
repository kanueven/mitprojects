class Student:
    def __init__(self,name,age):
        self.age = age
        self.name = name
    
    def get_student_info(self):
        full_info = f"Name: {self.name}, Age: {self.age}"
        return full_info
    
# student1 = Student("Stacey",20)
# print(student1.get_student_info())


class Product:
    def __init__(self,prodcut_name,price,quantity):
        self.product_name = prodcut_name
        self.price = price
        self.quantity = quantity
    def get_product_info(self):
        product_info = f"Product Name: {self.product_name}, Price: {self.price}, Quantity: {self.quantity}"
        return product_info
    def total_price(self):
        total = self.price *self.quantity
        return total
    def restock(self,additional_quantity):
        self.quantity += additional_quantity
        return self.quantity
    
# product1 = Product("Airfryer",1500,3)
# print(product1.get_product_info())
# print("Total Price:",product1.total_price())
        