#Task 1: Creating & Manipulating Dataframes
#Create dataframe form dictionary

import pandas as pd

data = {"Name": ['Alice', 'Bob', 'Charlie'],
"Age": [25, 30, 35],
"City": ['New York', 'Los Angeles', 'Chicago']}

# Converting Dictionary to df
df = pd.DataFrame(data)
print(df)

#Saving dataframe in variable called task1_df
task1_df = df

# 2.Add a new column
# #make a copy with copy method
task1_with_salary = task1_df.copy()

#Add a column called salary
task1_with_salary["Salary"] = [70000, 80000, 90000] 
print(task1_with_salary)

#3. Modify an existing column
#make a copy with the modifiied copy
task1_older= task1_with_salary.copy()
#Increase the age by 1 

task1_older["Age"] += 1
print(task1_older)

#4. Save Dataframe as csv
task1_older.to_csv("employees.csv", sep=',', index=False, header=True, encoding=None)

print(pd.read_csv('employees.csv'))

#Task2: Loading Data from csv and json
#1. Read data from a csv file:
task2_employees = pd.read_csv('employees.csv')
print(task2_employees)

#2. Read data from a json file
additional_employees = {
    "Name": ["Eve", "Frank"],
    "Age": [28, 40],
    "City": ["Miami", "Seattle"],
    "Salary": [60000, 95000]
}

import json
# Save the additional employees data to a JSON file
with open('additional_employees.json', 'w') as f:
    # Serialize the Python dictionary and write it to the file
    json.dump(additional_employees, f, indent=4)

json_employees = pd.read_json("additional_employees.json")
print(json_employees)

#3. Combine Dataframes
more_employees = pd.concat([task2_employees, json_employees], ignore_index=True)
print(more_employees)


#Task 3: Data Inspection - Using Head, Tail, and Info Methods
#1. Use head() method
first_three = more_employees.head(3)
print("First three rows:\n", first_three)

#2. Use tail() method
last_two = more_employees.tail(2)
print("Last two rows:\n", last_two)

#3. Get the shape of dataframe
employee_shape = more_employees.shape
print("Shape of the more_employees:", employee_shape)

#4. Use info() method
more_employees_info = more_employees.info()
print("Info of more_employees:\n", more_employees_info)


#Task 4: Data Cleaning
#1. Create a irty dataframe
dirty_data = pd.read_csv('/Users/rabiat.atanda/Desktop/Devs/CTD/Rabiat_Atanda_PythonCTD/CTD_python_homework/assignment4/dirty_data.csv')
print(dirty_data)

clean_data = dirty_data.copy()

#2. Remove duplicate rows from clean data
clean_data = clean_data.drop_duplicates()
print("After removing duplicates:\n", clean_data)

#3. Convert age to numeric and add missing values
clean_data["Age"] = pd.to_numeric(clean_data["Age"], errors='coerce')
print("After converting Age to numeric:\n", clean_data) 

#4. Convert Salary to numeric and replace placeholders with NAN
clean_data["Salary"] = pd.to_numeric(clean_data["Salary"].replace({'N/A': None, 'unknown': None}), errors='coerce')
print("After converting Salary to numeric:\n", clean_data)

#5. Fill numeric missing values using the filling() method
clean_data["Age"] = clean_data["Age"].fillna(clean_data["Age"].median())

clean_data["Salary"] = clean_data["Salary"].fillna(clean_data["Salary"].median())

print("After filling missing values:\n", clean_data)


#6. Convert hire date to datetime format
clean_data["Hire Date"] = pd.to_datetime(clean_data["Hire Date"], errors='coerce')
print("After converting Hire Date to datetime:\n", clean_data)

#7. Strip extra white spaces and Name and Department as uppercase
clean_data["Name"] = clean_data["Name"].str.strip().str.upper()
clean_data["Department"] = clean_data["Department"].str.strip().str.upper()
print("After stripping white spaces and converting to uppercase:\n", clean_data)    
