import numpy as np


def fetch_medal_tally(df, year, country):
    medal_tally = df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event', 'Medal'])
    flag = 0
    if year == 'Overall' and country == 'Overall':
        temp_df = medal_tally
    elif year == 'Overall' and country != 'Overall':
        flag = 1
        temp_df = medal_tally[medal_tally['region'] == country]
    elif year != 'Overall' and country == 'Overall':
        temp_df = medal_tally[medal_tally['Year'] == int(year)]
    elif year != 'Overall' and country != 'Overall':
        temp_df = medal_tally[(medal_tally['region'] == country) & (medal_tally['Year'] == int(year))]

    if flag == 1:
        x = temp_df.groupby('Year').sum()[['Gold', 'Silver', 'Bronze']].sort_values('Year').reset_index()
    else: 
        x = temp_df.groupby('region').sum()[['Gold', 'Silver', 'Bronze']].sort_values('Gold',ascending=False).reset_index()

   
    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']

    x['Gold'] = x['Gold'].astype('int')
    x['Silver'] = x['Silver'].astype('int')
    x['Bronze'] = x['Bronze'].astype('int')
    x['total'] = x['total'].astype('int')

    return x

def country_year_list(df):
    countries = np.unique(df['region'].dropna().values).tolist()
    countries.sort()
    countries.insert(0, 'Overall')

    years = df['Year'].unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    return countries, years
def participating_nations(df):
    nations_over_time = df.drop_duplicates(['Year', 'region'])['Year'].value_counts().reset_index().sort_values(by='Year')
    return nations_over_time

def most_successful(df, sport):
    most_successful = df.dropna(subset=['Medal'])
    if sport != 'Overall':
        most_successful = most_successful[most_successful['Sport'] == sport]

    top15 = most_successful['Name'].value_counts().head(15).reset_index()
    top15.columns = ['Name', 'Medal_Count']

    result = top15.merge(df, on='Name', how='left')[['Name','Sport','region','Medal_Count']].drop_duplicates()

    return result