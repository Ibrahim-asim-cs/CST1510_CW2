"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""
# Question: Which continent has the highest average number of COVID-19 cases?
from app_model.covid import CovidRecord, CovidAnalysis
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox(
    "Group by (text column)",
    text_columns,
    index=text_columns.index("continent")
)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

# Country statistics using OOP
st.subheader("Country Statistics")

country = st.selectbox("Select a country", sorted(df["country"].unique()))

row = df[df["country"] == country].iloc[0]

record = CovidRecord(
    row["country"],
    row["cases"],
    row["deaths"],
    row["recovered"]
)

c1, c2 = st.columns(2)

c1.metric("Death-to-case ratio", f"{record.death_rate()}%")
c2.metric("Recovery rate", f"{record.recovery_rate()}%")

# Dataset analysis using OOP
analysis = CovidAnalysis(df)

st.subheader("Overall COVID-19 Statistics")

col1, col2 = st.columns(2)

col1.metric("Total cases", f"{analysis.total_cases():,}")
col2.metric("Total deaths", f"{analysis.total_deaths():,}")

st.write("Highest average cases:", analysis.highest_average_continent())

st.subheader("Top 10 countries by cases")

top = analysis.top_countries()
st.bar_chart(top.set_index("country")["cases"])