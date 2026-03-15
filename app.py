import streamlit as st
import pandas as pd
import preprocess, helper
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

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

if user_menu == 'Overall Analysis':
        # No. of events, cities ..
    events = (olympic['Event'].unique().shape[0])
    cities = (olympic['City'].unique().shape[0] )
    year = (olympic['Year'].unique().shape[0] - 1)
    sports = (olympic['Sport'].unique().shape[0])
    names = (olympic['Name'].unique().shape[0])
    region = (olympic['region'].unique().shape[0])

    st.title('Top Statistics')
    col1, col2, col3 = st.columns(3)

    with col1:
        st.header('Events')
        st.title(events)
    with col2:
        st.header('Cities')
        st.title(cities)
    with col3:
        st.header('Year')
        st.title(year)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.header('Sports')
        st.title(sports)
    with col2:
        st.header('Athletes')
        st.title(names)
    with col3:
        st.header('Events')
        st.title(region)

    st.title('Participating Nations Over Time')
    nations_over_time = helper.participating_nations(olympic)

    fig = px.line(
    nations_over_time,
    x='Year',
    y='count',
    title='Number of Participating Nations Over Time'
    )

    st.plotly_chart(fig)

    st.title('No. of Events over time')
 
    Medal_analysis = olympic.dropna(subset=['Medal'])

    Medal_analysis.drop_duplicates(
        subset=['Team','NOC','Year','City','Sport','Event','Medal'],
        inplace=True
    )

    x = Medal_analysis.pivot_table(
        index='Sport',
        columns='Year',
        values='Event',
        aggfunc='count'
    ).fillna(0).astype(int)

    fig, ax = plt.subplots(figsize=(30,20))
    sns.heatmap(x, annot=True, ax=ax)
    st.pyplot(fig)

    st.title("Most successful athelets")
    sport_list = olympic['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, "Overall")

    select_sport_list = st.selectbox('Select a Sport', sport_list)
    x = helper.most_successful(olympic, select_sport_list)
    st.table(x)
