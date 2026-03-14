import streamlit as st
import pandas as pd

olympic = pd.read_csv('athlete_events.csv')
noc_regions = pd.read_csv('noc_regions.csv')

