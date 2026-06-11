# Online Sales Analysis

## Project Description

Online Sales Analysis is a Python-based inventory and shopping cart management application developed as part of the Introduction to Git and GitHub final project assignment.

The project demonstrates the application of Object-Oriented Programming (OOP) principles together with practical Git and GitHub workflows, including branching, merging, conflict resolution, version control, and repository management.

---

## Project Structure

```text
online_sales_analysis/
│
├── screenshots/
│
├── .gitignore
├── cart.py
├── config.json
├── main.py
├── product.py
├── product_manager.py
└── README.md
```

---

## Classes

### Product

The `Product` class represents a single product available in the inventory.

#### Attributes

* `name` - product name
* `price` - product price
* `quantity` - available quantity

#### Methods

* Display product information
* Update product quantity

---

### ProductManager

The `ProductManager` class manages all available products in the inventory.

#### Features

* Add products
* Remove products by name
* Display all products
* Calculate total inventory value

---

### Cart

The `Cart` class represents a customer shopping cart.

#### Features

* Add products to cart
* Display cart contents
* Calculate checkout total

---

## Program Workflow

The application performs the following steps:

1. Creates a product inventory.
2. Adds multiple products to the inventory.
3. Updates product information through the ProductManager class.
4. Creates a shopping cart.
5. Adds selected products to the shopping cart.
6. Displays cart contents.
7. Calculates the total checkout amount.

---

## Git and GitHub Features Demonstrated

During development, the following Git concepts were used:

* Repository cloning
* Local and remote repositories
* Branch creation
* Feature branch workflow
* Merge operations
* Merge conflict resolution
* Commit history management
* Git ignore configuration
* GitHub synchronization

Branches used in the project:

* `main`
* `add-product-removal`
* `add-cart-functionality`

---

## Files Excluded from Version Control

The project uses a `.gitignore` file to exclude:

* `config.json`
* Screenshot files (`.png`, `.jpg`, `.jpeg`)
* Python cache files

This prevents sensitive information and temporary files from being uploaded to GitHub.

---

## Technologies Used

* Python 3
* Git
* GitHub
* Visual Studio Code

---

## Author

Aleksandar Brankovic

GitHub Profile:

https://github.com/Aleksandar2017
