# s = "one,two,three"
# words = s.split(',')
# print(words)

# try:
#     age = int(input("Enter age: "))

# except Exception:
#     print("Please enter valid number")


# try:
#     num = int(input("eg"))
#     print(10 / num)

# except Exception:
#     print("Invalid number")

# except Exception:
#     print("Cannot divide by zero")


# else:
#     print("Executed successfully")

import pandas as pd 
df = pd.read_csv("data.csv")
# print(df)
# print(df[df['Duration'] > 100])
# print(df[df['Calories'] > 100])
# print(df[(df["Pulse"] > 100 ) & (df['Pulse'] < 110)])
# print(df[(df['Duration'] == 45) & (df['Calories'] > 300)])

# print(df['Duration'].mean())
# print(df['Pulse'].mean())
# print(df['Calories'].max())
# print(df['Pulse'].min())
# print(df['Calories'].median())
# print(df['Pulse'].std())
# print(df.describe())

# print(df.isnull().sum())

# ndf = df.dropna()
# print(ndf.to_string())

# print(df[df['Calories'].isna()])
# print(df['Calories'].fillna(0,inplace=True))

# print(df['Calories'].fillna(df['Calories'].mean(),inplace=True))
# print(sorted(df['Calories']))
# print(df.sort_values('Calories',ascending = False))

# print(df.sort_values(['Duration','Calories']))

# print(df['Calories'].sum())
# print(df['Duration'].max())
# print(df['Duration'].min())
# print(df['Pulse'].sum())
# print(df["Calories"].max() - df["Calories"].min())

# print(df.groupby("Duration")["Calories"].mean())
# print(df.groupby("Duration")["Pulse"].max())
# print(df['Duration'].value_counts())

# print(df.groupby('Duration')['Calories'].sum())

# print(df.groupby('Duration')['Maxpulse'].mean())

# print(df['Duration'].value_counts())
# print(df['Duration'].mode())
# print(df[df['Duration'] ==60].count())

# df["Pulse_Diff"] = df["Maxpulse"] - df["Pulse"]
# print(df["Pulse_Diff"])

# df["Calories_Per_Min"] = df["Calories"] / df["Duration"]
# # print(df['Calories_Per_Min'])

# print(df['Calories_Per_Min'].max())
# df["High_Calorie"] = ["Yes" if i > 500 else "No" for i in df["Calories"]]

# print(df)

# df['Long_Workout'] = [True if i> 100 else False for i in df['Duration']]

# print(df)

# print(df.nlargest(10, "Calories"))
# print(df.nsmallest(10, "Calories"))

# print(df.corr(numeric_only=True))
# print(df.corr(numeric_only=True)['Calories']) 

# corr = df.corr(numeric_only=True)['Calories'].drop('Calories')  # drop self-correlation (always 1.0)
# print(corr.sort_values(ascending=False))
# print(corr.abs().idxmax(), corr[corr.abs().idxmax()])

# corri= df.corr(numeric_only=True)
# strong_corri = corri['Calories'].abs().sort_values(ascending= False)
# print(strong_corri)

# print(df['Pulse'].max())
# print(df['Calories'].min())

# print(df.duplicated().sum())
# print(df.drop_duplicates())

import matplotlib.pyplot as plt

# df.plot(x = 'Duration', y = 'Calories')
# df.plot(x = 'Pulse', y = 'Calories')
# df["Pulse"].plot(kind = 'box')
# df.plot(kind = 'scatter',x = 'Pulse', y = 'Maxpulse')
# df["Duration"].plot(kind = 'heatmap')
# plt.show()
# import matplotlib

# print(dir(matplotlib))

# print(df[df['Duration'] > 60]['Calories'].mean())
# print(df[df['Pulse']>df['Pulse'].mean()])
# print(df.groupby('Duration')['Calories'].mean())
# print(df.sort_values('Calories',ascending = False).head())
# print(len(df[df['Calories']>df['Calories'].mean()]))
# print((df['Calories']>df['Calories'].mean()).sum())

# percentage = (len(df[df['Duration'] == 60]) / len(df) * 100)
# print(percentage)
# or
# print((df["Duration"].eq(60).mean()) * 100)
# print(df[df["Pulse"]>df['Maxpulse']])
# print(df.groupby('Duration')['Calories'].max())

# df['calories_per_min'] = df['Calories'] /df['Duration']
# print(df.loc[df['calories_per_min'].idxmax()])


import numpy as np
# arr = np.array([1, 2, 3, 4, 5])
# arr = np.array(42)
# print(arr)

# numbers = [1,2,3,4,5,6]
# d = {}
# for i in numbers:
#     if i%2!=0:
#      d[i] = i**2
# print(i)

# you = "101|Aisha|IT"
# print(you.split('|'))

import pandas as pd
 
data = pd.read_csv("nba.csv", index_col ="Name")

# first = data.loc["Avery Bradley"]
# second = data.loc["R.J. Hunter"]
 
# print(first, "\n\n\n", second)

# first = data["Age"]
 
# print(first)


data = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])

# # Accessing the index
# print("Original Index:", data.index)

# # Modifying the index
# data.index = ['w', 'x', 'y', 'z']
# print("Modified Series:\n", data)


import streamlit as st

st.title("GeeksforGeeks")
st.write("Welcome to Streamlit!")
st.header("Student Information")
st.subheader("Academic Details")
print("GFG")
st.write("Welcome to Streamlit")
st.write(100)

# class MyClass:
#   x = 5
# p1 = MyClass()
# print(p1.x)

# class Person:
    # def __init__(self, name, age=18): # default values
#   def __init__(self, name, age):
        # self.name = name
        # self.age = age

# p1 = Person("Linus", 28)
# p2 = Person("Max", 30)
# p3 = Person("Alex")

# print(p3.name,p3.age) # Alex 18
# print(p1.name,p1.age) # Linus 28
# print(p1.age) # 28
# print(p2.name) # Max
# print(p2.age) # 30

# class Person: 
# 	def __init__(self,name,age):
# 		self.name = name
# 		self.age = age
# 	def greet(self):
#             print("Hello, my name is " + self.name)
# # Create an object
# p1 = Person('John',36)
# # Call the greet method
# p1.greet()

# class Car:
#   def __init__(self, brand, model, year):
#     self.brand = brand
#     self.model = model
#     self.year = year

#   def display_info(self):
#     print(f"{self.year} {self.brand} {self.model}")  # 2020 Toyota Corolla

# car1 = Car("Toyota", "Corolla", 2020)
# car1.display_info()

# Class Properties vs Object Properties

# class Person:
#   species = "Human" # Class property

#   def __init__(self, name):
#     self.name = name # Instance property

# p1 = Person("Emil")
# p2 = Person("Tobias")

# print(p1.name) #Emil
# print(p2.name) #Tobias
# print(p1.species) # human
# print(p2.species) # human

# Modifying Class Properties

# class Person:
#   lastname = ""

#   def __init__(self, name):
#     self.name = name

# p1 = Person("Linus")
# p2 = Person("Emil")

# Person.lastname = "Refsnes"

# print(p1.lastname) #Refsnes
# print(p2.lastname)  #Refsnes

# Add New Properties

# class Person:
#   def __init__(self, name):
#     self.name = name

# p1 = Person("Tobias")

# p1.age = 25
# p1.city = "Oslo"

# print(p1.name)
# print(p1.age) # 25
# print(p1.city) # Oslo

# class Rectangle:
# 	def __init__(self,width,height):
# 		self.width = width
# 		self.height = height
# 	def area(self):
# 		return self.width * self.height

# r1 = Rectangle(3,12)
# print(r1.area())

import pandas as pd
 
# transactions = [
 
#     {"customer": "A", "amount": 100, "status": "SUCCESS"},
 
#     {"customer": "B", "amount": 200, "status": "FAILED"},
 
#     {"customer": "A", "amount": 150, "status": "SUCCESS"},
 
#     {"customer": "C", "amount": None, "status": "SUCCESS"},
 
#     {"customer": "B", "amount": 50, "status": "SUCCESS"}
 
# ]
 
# df = pd.DataFrame(transactions)
 
# d = {}
 
# for i in transactions: 
#     if i['status'] == 'SUCCESS':
#         customer= i["customer"]
#         amount = i['amount'] or 0

#         d[customer]= d.get(customer,0) + amount
# print(d)

import pandas as pd

employees = [
    {"name": "Aisha", "department": "IT", "salary": 70000},
    {"name": "Meera", "department": "IT", "salary": 90000},
    {"name": "Rohan", "department": "HR", "salary": 50000}
]

df = pd.DataFrame(employees)

df.groupby('department')['salary'].sum()

# import streamlit as st

# if st.button("click"):
#     # st.balloons()
#     st.toast()

# def split_and_join(line):
#     line = line.split(" ")
#     line = "-".join(line)
#     return line

# if __name__ == '__main__':
#     line = input()
#     result = split_and_join(line)
#     print(result)

# def swap_case(s):
#     return s.swap_case()

# if __name__ == '__main__':
# #     s = input()
# #     result = swap_case(s)
# #     print(result)

# s = input()
# print(s.swapcase())

# def print_full_name(first_name, last_name):
#     # Write your code here
#      return f"Hello {first_name} {last_name}! You just delved into python"
#     # return f"Hello {first} {last}! You just delved into python"
# if __name__ == '__main__':
#     first_name = 'yogi'
#     last_name = 'andariya'
#     print_full_name(first_name, last_name)


d = {'a':40,'b':20,'a':30}
r=dict(reversed(d))
print(r)