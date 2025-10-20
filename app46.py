class employee:

    def __init__ (self):
        print("Employee created!")
    def __del__ (self):
        print("Destuctor activated. Employee is deleted!")

obj=employee()

del obj