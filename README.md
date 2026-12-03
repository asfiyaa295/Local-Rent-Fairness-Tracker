# Local Rent Fairness Tracker

A Python and MySQL-based application that helps users analyze rental prices and compare rents for properties in the same location.

## About the Project

Local Rent Fairness Tracker is a simple rental price analysis application developed using Python and MySQL.

It allows users to store rental property details, search and manage rental records, view statistics, and compare property rents with the average rent of available records in the same location.

The main goal is to help users understand whether a listed rental price is relatively high, low, or close to the local average.

## Features

- Add new rental property details.
- View all stored rental records.
- Search properties by location.
- Update existing rental information.
- Delete rental records.
- View rental statistics.
- Compare rent with the average rent in a location.
- Export rental records to a CSV file.

## Technologies Used

- Python
- MySQL
- MySQL Connector
- CSV
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
Local-Rent-Fairness-Tracker/
│
├── main.py
├── database.py
├── insert_data.py
├── view_data.py
├── search_data.py
├── update_data.py
├── delete_data.py
├── statistics.py
├── fairness.py
├── export_csv.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

1. The user enters rental property information, such as property title, location, rent, and BHK.
2. Python processes the entered information.
3. The rental details are stored in a MySQL database.
4. Users can view, search, update, and delete rental records.
5. The fairness-check feature compares a property's rent with the average rent of available records in the same location.
6. Users can export rental information into a CSV file.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/asfiyaa295/Local-Rent-Fairness-Tracker.git
```

### 2. Open the Project Folder

```bash
cd Local-Rent-Fairness-Tracker
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

- Make sure MySQL Server is running.
- Create the required database and table.
- Configure your MySQL connection details in the database configuration file.

### 5. Run the Application

```bash
python main.py
```

## Rent Fairness Calculation

The application compares a property's rent with the average rent of existing rental records in the same location.

- Above average: The rent is higher than the local average.
- Below average: The rent is lower than the local average.
- Close to average: The rent is near the local average.

**Note:** This comparison is an estimate based on the records available in the database. It does not guarantee the actual market value or fairness of a rental property.

## Current Limitation

The fairness analysis depends on the rental records stored in the database. If there are no comparable records for a location, the application cannot provide a meaningful comparison.

## Future Improvements

- Integrate trusted rental datasets or authorized APIs.
- Develop a web-based user interface.
- Add machine learning to estimate rental prices.
- Improve rental comparisons using property size, location, and amenities.

## Learning Outcomes

Through this project, I practised:

- Python programming and modular code organization.
- Connecting Python applications with MySQL.
- Performing CRUD operations.
- Writing SQL queries.
- Handling exceptions.
- Exporting data using CSV.
- Using Git and GitHub for version control.

## Author

**Asfiya Muskan**

B.Tech – Artificial Intelligence and Machine Learning