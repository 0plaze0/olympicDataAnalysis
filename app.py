import streamlit as st
import pandas as pd
import preprocess, helper

olympic = pd.read_csv('athlete_events.csv')
noc_regions = pd.read_csv('noc_regions.csv')

olympic = preprocess.preprocess(olympic, noc_regions)

st.sidebar.title('Olympic Data Analysis')
user_menu = st.sidebar.radio(
    'Select a Option',
    ('Overall Analysis', 'Medal Tally', 'Country-Wise Analysis', 'Athlete wise Analysis')
)

if user_menu == 'Medal Tally':
    st.sidebar.header('Medal Tally')
    countries, years = helper.country_year_list(olympic)


    selected_country = st.sidebar.selectbox("Select Countries", countries)
    selected_year = st.sidebar.selectbox("Select Countries", years)

    medal_tally = helper.fetch_medal_tally(olympic, selected_year, selected_country)
    st.table(medal_tally)