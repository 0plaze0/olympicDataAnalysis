import pandas as pd

def preprocess(df, merge_df):
    # filter summer season
    df = df[df['Season'] == 'Summer']
    # merge noc
    df = df.merge(merge_df, on='NOC')
    # remove duplicate
    df.drop_duplicates(inplace=True)
    # add medal fields
    df = pd.concat([df,pd.get_dummies(df['Medal'])], axis=1)

    return df
    