# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 04:11:42 2025

@author: DICT
"""


import pandas as pd

class Car:
    def __init__(self, brand, model, year, price, color, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        self.color = color
        self.mileage = mileage
        
    def details(self):
        return {
            'Brand': self.brand,
            'Model': self.model,
            'Year': self.year,
            'Price': self.price,
            'Color': self.color,
            'Mileage': self.mileage
        }
    
    def __str__(self):
        return f"{self.brand} {self.model} ({self.year}) - ${self.price}"


class CarShowroom:
    def __init__(self):
        self.inventory = []
    
    def add_car(self, car):
        self.inventory.append(car)
    
    def view_cars(self):
        if not self.inventory:
            print("No cars available in the showroom.")
            return
        data = [car.details() for car in self.inventory]
        df = pd.DataFrame(data)
        print(df)
    
    def display_car_details(self, brand, model):
        for car in self.inventory:
            if car.brand.lower() == brand.lower() and car.model.lower() == model.lower():
                print("Car Details:")
                for k, v in car.details().items():
                    print(f"{k}: {v}")
                return
        print(f"No car found with brand '{brand}' and model '{model}'.")
    
    def sell_car(self, brand, model):
        try:
            for i, car in enumerate(self.inventory):
                if car.brand.lower() == brand.lower() and car.model.lower() == model.lower():
                    sold_car = self.inventory.pop(i)
                    print(f"Sold car: {sold_car}")
                    return
            raise ValueError(f"Car {brand} {model} not found in inventory.")
        except ValueError as e:
            print(f"Error: {e}")
    
    def buy_car(self, brand, model, year, price, color, mileage):
        new_car = Car(brand, model, year, price, color, mileage)
        self.inventory.append(new_car)
        print(f"Added car to showroom: {new_car}")


# Example usage:

showroom = CarShowroom()

# Adding cars to showroom
showroom.buy_car('Toyota', 'Camry', 2020, 24000, 'Red', 15000)
showroom.buy_car('Honda', 'Civic', 2019, 22000, 'Blue', 20000)
showroom.buy_car('Tesla', 'Model 3', 2021, 35000, 'White', 5000)

print("\nAvailable cars in showroom:")
showroom.view_cars()

print("\nDisplaying details of Honda Civic:")
showroom.display_car_details('Honda', 'Civic')

print("\nSelling Tesla Model 3:")
showroom.sell_car('Tesla', 'Model 3')

print("\nAvailable cars after selling:")
showroom.view_cars()

# Attempt to sell a car not in inventory to see exception handling
print("\nTrying to sell Ford Mustang (not in inventory):")
showroom.sell_car('Ford', 'Mustang')

# Add a new car
print("\nBuying a new car - Ford Mustang:")
showroom.buy_car('Ford', 'Mustang', 2022, 27000, 'Black', 0)

print("\nAvailable cars after buying new car:")
showroom.view_cars()
