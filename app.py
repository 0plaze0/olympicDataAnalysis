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
if user_menu == 'Country-Wise Analysis':

    st.title('Country Wise Analysis')

    country_list = olympic['region'].dropna().unique().tolist()
    country_list.sort()
    country_list.insert(0, 'Overall')

    select_country = st.selectbox('Select a Country', country_list)
    country_table = helper.country_analysis(olympic, select_country)

    st.title(f'{select_country} country analysis')
    st.title('Participating Nations Over Time')
    country_table = country_table.rename(columns={'count':'Medal'})

    fig = px.line(
        country_table,
        x='Year',
        y='Medal',
        title='Number of Participating Nations Over Time'
    )

    st.plotly_chart(fig)

    st.header('Medals Own Over the year')

    heatmap_data = helper.country_analysis_heatmap(olympic, select_country)

    if heatmap_data is None:
        st.write("No medal data available for this country.")
    else:
        fig, ax = plt.subplots(figsize=(20,10))
        sns.heatmap(heatmap_data, annot=True, ax=ax)
        st.pyplot(fig)

if user_menu == 'Athlete wise Analysis':
    st.title('Athelete Analysis')

    st.header("Athelete Age vs Medal")

    althlete_df = olympic.drop_duplicates(subset=['Name', 'region'])
    x1 = althlete_df['Age'].dropna()
    x2 = althlete_df[althlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = althlete_df[althlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = althlete_df[althlete_df['Medal'] == 'Bronze']['Age'].dropna()

    fig, ax = plt.subplots()

    sns.kdeplot(x1, label="Overall", ax=ax)
    sns.kdeplot(x2, label="Gold", ax=ax)
    sns.kdeplot(x3, label="Silver", ax=ax)
    sns.kdeplot(x4, label="Bronze", ax=ax)

    ax.legend()

    st.pyplot(fig)

    st.header('Height vs Weight')

    sports = olympic['Sport'].unique().tolist()
    sports.sort()
    sports.insert(0, 'Overall')

    select_sport = st.selectbox('Select a sport', sports)

    tableHeightWeight = helper.get_height_weight(olympic, select_sport)

    fig, ax = plt.subplots(figsize=(10,10))

  
    sns.scatterplot(tableHeightWeight, x='Weight', y='Height', hue='Medal', style='Sex', ax=ax)
    st.pyplot(fig)
