import pandas as pd
import os


DATA = os.path.join(os.path.dirname(__file__), "spanish_top_1000.csv")
TOP_10 = 10
TOP_50 = 50
TOP_100 = 100
TOP_250 = 250
TOP_500 = 500
TOP_1000 = 1000

df = pd.read_csv(DATA)
data_dict = df.to_dict()

rank = data_dict["rank"]
spanish = data_dict["spanish"]
base_form = data_dict["base_form"]
english = data_dict["english"]


def get_data(i):
    return rank[i], spanish[i], base_form[i], english[i]