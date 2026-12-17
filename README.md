# COVID-19 Data Analysis Dashboard

A Python based web application developed for the CST1510 CW2 at Middlesex University Dubai.

The application allows registered users to explore, analyse and manage COVID-19 data through an interactive dashboard.

## Live Application

Access the deployed COVID-19 dashboard here:

[COVID-19 Dashboard](https://ibrahim-covid-dashboard.streamlit.app/)

## Features

- COVID-19 data collection through a public API.
- User registration and login.
- Secure password hashing using bcrypt.
- SQLite database storage.
- Data searching, sorting and filtering.
- Interactive charts and statistics.
- Adding, editing and deleting records.
- Object-oriented programming using CovidRecord and CovidAnalysis classes.
- 15 automated tests using pytest.

## Data Source

COVID-19 data is collected from the disease.sh API:

https://disease.sh/v3/covid-19/countries

## Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- bcrypt
- Requests
- pytest

## Installation and Usage

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Fetch the dataset:

```bash
python fetch_data.py
```

Initialise the database:

```bash
python load_data.py
```

Launch the application:

```bash
streamlit run main.py
```

## Project Structure

| File or folder | Purpose |
|---|---|
| main.py | Registration and login page |
| fetch_data.py | API data collection |
| load_data.py | Database initialisation |
| app_model/ | Backend functions and classes |
| pages/ | Data, Dashboard and Manage pages |
| DATA/ | Dataset and local database |
| tests/ | Automated testing |
| requirements.txt | Required Python libraries |

## Testing

Run the automated tests using:

```bash
python -m pytest -v
```

Latest test results: 15 passed, 0 failed.

## Security

Passwords are hashed using bcrypt. Private database files and sensitive credentials are excluded from GitHub using .gitignore.

## Deployment

The application is launched using Streamlit Community Cloud
and connected to the GitHub repository.

Python 3.12 is used with pinned dependency versions in
requirements.txt

The database is automatically initialised using raw.csv
if the records table does not exist

Cloud database changes may not persist after restarts

## Future Improvements

- AI-powered data assistant.
- Additional data visualisations.
- Improved user access controls.

## Author

Ibrahim
Cybersecurity and Digital Forensics - Year 1
Middlesex University Dubai
CST1510 — Coursework 2