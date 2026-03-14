import streamlit as st
import pandas as pd
import preprocess

olympic = pd.read_csv('athlete_events.csv')
noc_regions = pd.read_csv('noc_regions.csv')

olympic = preprocess.preprocess(olympic, noc_regions)

