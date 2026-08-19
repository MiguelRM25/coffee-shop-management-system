# Cafeteria Management System

Desktop application developed in **Python** and **MySQL** for managing a cafeteria, 
including customers, employees, suppliers, inventory, food, beverages, ingredients, 
and sales.

## Project Overview

This system was developed to improve cafeteria administration by replacing manual 
processes with a digital management system. It centralizes the management of 
customers, employees, suppliers, ingredients, products, flavors, food, and beverages
into a single application, improving organization and reducing administrative errors.

One of the main features of this project is its scalability. The system allows users 
to create, update, delete, search, and modify the database structure, making it 
flexible and easy to adapt to future requirements.

---

# Interface

The graphical user interface (GUI) was developed in **Python** using 
**Object-Oriented Programming (OOP)** to improve code organization, readability, 
and maintainability.

The source code includes comments to make it easier to understand the functionality of 
each module.

When the application starts, the user is presented with a welcome screen. After 
launching the application, the main menu provides access to all available system modules.

The main operations available are:

- Create records
- Delete records
- Update records
- Search records
- Modify the database structure

The interface was designed to provide quick and intuitive access to all the system's features.

## Welcome Screen

This is the first screen displayed when the application starts.

![Welcome Screen](imagenes/welcome.png)


## Main Menu

The main menu provides access to all available modules in the system.

![Main Menu](imagenes/main.png)



## Create Records

Users can create new records for customers, employees, suppliers, products, ingredients, food, 
beverages, and other available modules.

The example below shows the **Employee** registration form.

![Create Employee](imagenes/create.png)

After entering the required information, the record is automatically stored in the database.

![Employee Form](imagenes/Employee.png)



## Delete Records

The **Delete** module allows users to remove existing records.

Records can be searched using the employee ID or email address before being deleted.

![Delete Employee](imagenes/delete.png)



## Update Records

The **Update** module allows users to modify existing information.

After searching for a record using the employee ID or email address, the system displays the 
stored information so it can be edited and updated.

![Update Employee](imagenes/update.png)


## Search Records

The **Search** module allows users to find stored information quickly.

Users can search using different criteria depending on the selected module. Search results can also 
be exported as **PDF** or **TXT** files.

![Search Employee](imagenes/search.png)



## Modify Database Structure

One of the most important features of the application is the ability to modify the database structure.

This module allows administrators to add, remove, or modify table fields, making the application 
scalable and adaptable to future business requirements.

![Modify Structure](imagenes/modify.png)



# Technologies Used

- Python 3.8+
- MySQL
- CustomTkinter
- Tkinter
- Pillow (PIL)
- mysql-connector-python
- Object-Oriented Programming (OOP)



# Installation

1. Clone or download this repository.
2. Install the project dependencies:

```bash
pip install -r requirements.txt
```

3. Run `Base_de_datos_CAFE.py`.
4. Enter your MySQL username and password when prompted.
5. The application will automatically create the database and all required tables.
6. Run `interfaz_poo.py` to start the application.



# Features

- User-friendly graphical interface.
- Automatic database creation.
- CRUD operations (Create, Read, Update, Delete).
- Database structure modification.
- Customer management.
- Employee management.
- Supplier management.
- Product management.
- Ingredient management.
- Food management.
- Flavor management.
- Beverage management.
- Export search results to PDF and TXT.



# Project Structure


cafeteria-management-system/
│
├── imagenes/
├── Base_de_datos_CAFE.py
├── conexion.py
├── altas.py
├── bajas.py
├── cambios.py
├── consultas.py
├── estructura.py
├── interfaz_poo.py
├── requirements.txt
├── README.md
└── LICENSE



# Author

**Miguel RM**

Bachelor's Degree in Computer Systems

Mexico

