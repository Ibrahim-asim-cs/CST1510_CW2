import pandas as pd

from app_model.covid import CovidRecord, CovidAnalysis
from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user
from app_model.records import add_record, count_records, delete_record, get_all_records, search_records, update_record

#Test 1 - Death-to-case ratio
def test_death_rate():
    record = CovidRecord("TestCountry", 1000, 10, 900)
    assert record.death_rate() == 1.0


#test 2 - Recovery rate
def test_recovery_rate():
    record = CovidRecord("TestCountry", 1000, 10, 900)
    assert record.recovery_rate() == 90.0


#tset 3 - Zero cases (edge case)
def test_zero_cases():
    record = CovidRecord("TestCountry", 0, 0, 0)
    assert record.death_rate() == 0
    assert record.recovery_rate() == 0


#sample data for analysis tests
def sample_data():
    return pd.DataFrame({
        "country": ["Country A", "Country B", "Country C"],
        "continent": ["Asia", "Europe", "Asia"],
        "cases": [1000, 2000, 500],
        "deaths": [10, 20, 5]
    })


#test 4 - Total cases
def test_total_cases():
    analysis = CovidAnalysis(sample_data())
    assert analysis.total_cases() == 3500


#TEST 5 - Total deaths
def test_total_deaths():
    analysis = CovidAnalysis(sample_data())
    assert analysis.total_deaths() == 35


#TEST 6 - Highest average continent
def test_highest_average_continent():
    analysis = CovidAnalysis(sample_data())
    assert analysis.highest_average_continent() == "Europe"


#TEST 7 - Top countries
def test_top_countries():
    analysis = CovidAnalysis(sample_data())
    top = analysis.top_countries()
    assert top.iloc[0]["country"] == "Country B"

# Create a temporary database
def make_db(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def make_records(tmp_path):
    conn = make_db(tmp_path)
    pd.DataFrame({
        "name": ["a", "b"],
        "score": [1.0, 2.0]
    }).to_sql("records", conn, index=False)
    return conn


# TEST 8 - Successful registration and login
def test_register_then_login(tmp_path):
    conn = make_db(tmp_path)
    assert register_user(conn, "anna", "longenough1")[0] is True
    assert login_user(conn, "anna", "longenough1")[0] is True
    conn.close()


# TEST 9 - Incorrect password
def test_wrong_password(tmp_path):
    conn = make_db(tmp_path)
    register_user(conn, "anna", "longenough1")
    assert login_user(conn, "anna", "wrongpassword")[0] is False
    conn.close()


# TEST 10 - Duplicate username
def test_duplicate_username(tmp_path):
    conn = make_db(tmp_path)
    register_user(conn, "anna", "longenough1")
    assert register_user(conn, "ANNA", "longenough1")[0] is False
    conn.close()


# TEST 11 - Password hashing
def test_password_hashing(tmp_path):
    conn = make_db(tmp_path)
    register_user(conn, "anna", "longenough1")
    assert "longenough1" not in get_user(conn, "anna")[2]
    conn.close()


# TEST 12 - Add a record
def test_add_record(tmp_path):
    conn = make_records(tmp_path)
    add_record(conn, {"name": "c", "score": 3.0})
    assert count_records(conn) == 3
    conn.close()


# TEST 13 - Update and delete
def test_update_delete(tmp_path):
    conn = make_records(tmp_path)
    update_record(conn, 1, "score", 9.0)
    assert get_all_records(conn).iloc[0]["score"] == 9.0
    delete_record(conn, 1)
    assert count_records(conn) == 1
    conn.close()


# TEST 14 - Search records
def test_search_records(tmp_path):
    conn = make_records(tmp_path)
    assert len(search_records(conn, "name", "a")) == 1
    conn.close()


# TEST 15 - Block invalid SQL column
def test_invalid_column(tmp_path):
    conn = make_records(tmp_path)
    try:
        search_records(conn, "score; DROP TABLE records", "x")
        assert False
    except ValueError:
        pass
    finally:
        conn.close()