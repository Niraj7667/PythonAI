# class dog:
#     """
#     Docstring for dog
#     """
#     def __init__(self,name):
#         self.name = name
    
#     def sit(self):
#         print(f"{self.name} is sitting")

# mydog = dog("beru")
# mydog.sit()

# class cha(dog):

#     def __init__(self,name):
#         super().__init__(name)
    
#     def search(self):
#         print(f"{self.name} searching")

# dogg = cha("don")
# dogg.search()
# dogg.sit()


# def main():
#     print("Hello from nlp!")


# if __name__ == "__main__":
#     main()



# from pathlib import Path

# path = Path("nope.txt")
# contents = path.read_text()
# lines = contents.splitlines()

# # for line in lines:
# #     print(line)

# msg = "I Love You"
# path.write_text(contents + msg)

# prompt = "How many tickets do you need? "
# num_tickets = input(prompt)
# try:
#     num_tickets = int(num_tickets)
# except ValueError:
#     print("Please try again.")
# else:
#     print("Your tickets are printing.")

# users = []
# users.append('amy')
# users.append('val')
# users.append('bob')
# users.append('mia')
# users.insert(0, 'joe')
# users.insert(3, 'bea')

# print(users)
# print(sorted(users))
# print(sorted(users, reverse=True))
# print(users)

# numbers = list(range(1, 1000001))
# print(numbers)
# finishers = ['kai', 'abe', 'ada', 'gus', 'zoe']
# last_three = finishers[:]
# finishers[0] = "aasdf"
# print(last_three)
# print(finishers == last_three)

# squares = [x**2 for x in range(11)]
# print(squares)

# names = ['kai', 'abe', 'ada', 'gus', 'zoe']

# upper_n = [name.upper() for name in names]
# print(upper_n)

#tuples
# dimensions = (800, 600)
# for dimension in dimensions:
#     print(dimension)
# # Overwriting a tuple
# dimensions = (800, 600)
# print(dimensions)
# dimensions = (1200, 900)
# print(dimensions)

# dogs = []
# dogs.append('willie')
# dogs.append('hootz')
# dogs.append('peso')
# dogs.append('goblin')
# for dog in dogs:
#     print(f"Hello {dog}!")
# print("I love these dogs!")
# print("\nThese were my first two dogs:")
# old_dogs = dogs[:2]
# for old_dog in old_dogs:
#     print(old_dog)
# del dogs[0]
# dogs.remove('peso')
# print(dogs)

# alien = {'color' : 'green',
#          'points' : 5,
#          'jen': 'python',
#     'sarah': 'c',
#     'edward': 'ruby',
#     'phil': 'python',}
# # print(alien)
# # alien['mass'] = 15
# # print(alien)
# # alien['mass'] = 20
# # print(alien)
# # del alien['mass']
# # print(alien)

# for key , value in alien.items():
#     print(f"{key} ---> {value}")

# for key in sorted(alien.keys()):
#     print(key)

# for value in alien.values():
#     print(value)

# print(len(alien))

# fav_languages = {
#     'jen': ['python', 'ruby'],
#     'sarah': ['c'],
#     'edward': ['ruby', 'go'],
#     'phil': ['python', 'haskell'],
# }

# for k,v in fav_languages.items():
#     print(f"{k}: ")
#     for val in v:
#         print(f"- {val}")

# users = {
#     'aeinstein': {
#         'first': 'albert',
#         'last': 'einstein',
#         'location': 'princeton',
#         },
#     'mcurie': {
#         'first': 'marie',
#         'last': 'curie',
#         'location': 'paris',
#         },
#     }
# for username, user_dict in users.items():
#     full_name = f"{user_dict['first']} "
#     full_name += user_dict['last']
#     location = user_dict['location']
#     print(f"\nUsername: {username}")
#     print(f"\tFull name: {full_name.title()}")
#     print(f"\tLocation: {location.title()}")

# squares = {x:x**2 for x in range(11)}
# print(squares)

# group_1 = ['kai', 'abe', 'ada', 'gus', 'zoe']
# group_2 = ['jen', 'eva', 'dan', 'isa', 'meg']

# group = {group1:group2 for group1,group2 in zip(group_1,group_2)}
# print(group)

# aliens = []
# # Make a million green aliens, worth 5 points
# #   each. Have them all start in one row.
# for alien_num in range(1_000_000):
#     new_alien = {
#         'color': 'green',
#         'points': 5,
#         'x': 20 * alien_num,
#         'y': 0
#     }
#     aliens.append(new_alien)
# # Prove the list contains a million aliens.
# num_aliens = len(aliens)
# print("Number of aliens created:")
# print(num_aliens)

# banned_users = ['ann', 'chad', 'dee']
# user = 'erin'
# if 'ann'  in banned_users:
#     print("You can play!")

# players = []
# if players:
#     for player in players:
#         print(f"Player: {player.title()}")
# else:
#     print("We have no players yet!")

# prompt = "\nTell me something, and I'll "
# prompt += "repeat it back to you."
# prompt += "\nEnter 'quit' to end the program. "
# active = True
# while active:
#     message = input(prompt)
#     if message == 'quit':
#         active = False
#     else:
#         print(message)


# pets = ['dog', 'cat', 'dog', 'fish', 'cat',
#         'rabbit', 'cat']
# print(pets)
# while 'cat' in pets:
#     print(1)
#     pets.remove('cat')
# print(pets)

# def greet(user,friend=None):
#     """greeting"""
#     print(f"greeet {user} friend {friend}")
#     return user.title()
# print(greet("niraj","ravi"))

# def fun(name,*temp,**doub):
    
#     print("temp")
#     for t in temp:
#         print(f"-- {t}")
    
#     for k,v in doub.items():
#         print(f"{k} --> {v}")

# usernames = ['hannah', 'ty', 'margot']
# emp = []
# fun(1,'mushrooms', 'peppers',
#         'onions', 'extra cheese',names="khan",Hero="Niraj")
# print(usernames)
# print(emp)

# from other import make_p as p

# p("medium",'pepperonu')
# p('small', 'bacon', 'pineapple')

# class Car:
#     """car model"""
#     def __init__(self,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year

#         self.fuel_capacity = 15
#         self.fuel_level = 0
    
#     def fill(self):
#         self.fuel_level = self.fuel_capacity
#         print("tank is full")
#     def drive(self):
#         print("car is moving")

#     def add_fuel(self,amount):
#         if(self.fuel_level + amount < self.fuel_capacity):
#             self.fuel_level += amount
#             print("fuel_added")
#         else:
#             print("The tank won't hold that much.")

# my_car = Car('audi', 'a4', 2021)

# print(my_car.make)
# print(my_car.model)
# print(my_car.year)

# my_car.fill()
# my_car.drive()

# my_car = Car('audi', 'a4', 2024)
# my_old_car = Car('subaru', 'outback', 2018)
# my_truck = Car('toyota', 'tacoma', 2020)
# my_old_truck = Car('ford', 'ranger', 1999)

# my_new_car = Car('audi', 'a4', 2024)
# my_new_car.fuel_level = 5

# class ElectricCar(Car):

#     def __init__(self,make,model,year):
#         super().__init__(make,model,year)
#          # Attributes specific to electric cars.
#         # Battery capacity in kWh.
#         self.battery = Battery()

#     def charge(self):
#         """Fully charge the vehicle."""
#         self.battery.charge_level = 100
#         print("The vehicle is fully charged.")
    
#     def fill(self):
#         print("this car has no fuel tank")
    


# class Battery:

#     def __init__(self,size = 85):
#         self.size = size
#         self.charge_level = 0
    
#     def get_range(self):
#         if self.size == 40:
#             return 150
#         elif self.size == 65:
#             return 225

# my_ecar = ElectricCar('nissan', 'leaf', 2024)
# my_ecar.charge()
# print(my_ecar.battery.get_range())
# my_ecar.drive()
# my_ecar.fill()

# from pathlib import Path


# path = Path("/Desktop/NLP/nop/nope.txt")
# # contents = path.read_text()

# path1 = Path("nop/files.txt")
# print(path1.exists())

# contents += "\nI love programming!"
# contents += "\nI love making games."

# path.write_text(contents)
# print(contents)


# from pathlib import Path

# try:
#     print(5/0)
# except ZeroDivisionError:
#     print("divide by zero")


# path = Path("siddhartha.txt")
# try:
#     contents = path.read_text()
# except FileNotFoundError:
#     msg = f"Can’t find file: {path.name}."
#     print(msg)

# class Account():
#     """Manage a bank account."""
#     def __init__(self, balance=0):
#         """Set the initial balance."""
#         self.balance = balance
#     def deposit(self, amount):
#         """Add to the balance."""
#         if amount > 0:
#             self.balance += amount
#         else:
#             print("negative balance can not be added")
#     def withdraw(self, amount):
#         """Subtract from the balance."""
#         if amount > 0:
#             self.balance -= amount
#         else:
#             print("amount is negative")

# myac = Account()
# myac.deposit(-99)
# myac.withdraw(-44)
# myac.deposit(99)
# myac.withdraw(44)
# print(myac.balance)

# import matplotlib.pyplot as plt

# x_values = [0, 1, 2, 3, 4, 5]
# squares = [0, 1, 4, 9, 16, 25]
# fig, ax = plt.subplots()
# ax.plot(x_values, squares)
# plt.show()

# import matplotlib.pyplot as plt

# x_val = list(range(1000))
# squares = [x**2 for x in x_val]

# plt.style.use('seaborn-v0_8')
# fig, ax = plt.subplots()
# ax.scatter(x_val,squares,s=10)
# plt.show()


import matplotlib.pyplot as plt
x_values = list(range(1000))
squares = [x**2 for x in x_values]
# Set overall style to use, and plot data.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.scatter(x_values, squares, s=10)
# Set chart title and label axes.
ax.set_title('Square Numbers', fontsize=24)
ax.set_xlabel('Value', fontsize=14)
ax.set_ylabel('Square of Value', fontsize=14)
# Set scale of axes, and size of tick labels.
ax.axis([0, 1100, 0, 1_100_000])
ax.tick_params(axis='both', labelsize=14)
plt.show()