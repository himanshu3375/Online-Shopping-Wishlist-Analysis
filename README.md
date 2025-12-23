## Online Shopping Wishlist Analysis Using Python (Pandas)

### Objective

The objective of this project is to analyze wishlist data from an online shopping platform using Python. The project focuses on identifying the most popular products, analyzing monthly demand trends, and understanding customer preferences. It also demonstrates the practical use of Pandas, NumPy, and Matplotlib for data analysis and visualization.

---

### Tools and Libraries Used

This project uses the following Python libraries:

* **Pandas** for data manipulation and analysis
* **NumPy** for generating random sample data
* **Matplotlib** for data visualization

---

### Project Description

In this project, a sample dataset representing online shopping wishlist data is created using NumPy. The dataset contains 50 records with the following attributes:

* User ID
* Item name
* Category
* Price
* Month

The generated data is stored in a Pandas DataFrame, which makes it easy to analyze and process.

First, the dataset is displayed using the `head()` function to understand its structure. After that, a statistical summary of the numerical data is generated using the `describe()` function. This summary provides important information such as the average price, minimum price, maximum price, and standard deviation of the wishlist items.

Next, demand analysis is performed by counting how many times each product appears in the wishlist. This helps identify the most frequently wished items. A bar chart is used to visually represent the demand for each product, making it easier to compare popularity among different items.

Monthly demand analysis is then carried out by grouping the data based on months and counting the number of wishlist entries for each month. This helps identify trends in wishlist activity across different months. A bar chart is also used to visualize monthly demand clearly.

---
