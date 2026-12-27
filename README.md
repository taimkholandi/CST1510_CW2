# COVID-19 Country Data App

My app shows COVID numbers for each country, like cases and deaths.
You can use it to compare countries.

**Data:** the [disease.sh](https://disease.sh/) API (`https://disease.sh/v3/covid-19/countries`).

## Features

- Sign up and log in (passwords are hashed with bcrypt)
- Search and sort the data
- See charts
- Add, edit and delete rows

## Install and run

You need Python. Open a terminal in the project folder and run:

```
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
python -m streamlit run main.py
```

Then make an account and log in.

## Structure

| File / folder | Job |
|---|---|
| `fetch_data.py` | gets the data from the API and saves it to `DATA/raw.csv` |
| `load_data.py` | copies the data into the database |
| `main.py` | home page: register and log in |
| `pages/` | Data, Dashboard and Manage pages |
| `app_model/` | database, users, records and login state |
| `tests/` | automatic tests |

## Tests

```
python -m pytest
```

They test the data cleaning, no internet, login and the database.

## AI use

I used AI (Claude) to help put together and fix the lab code, set up the tests and write this README.
