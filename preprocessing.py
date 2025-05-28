import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("Hazards_LABELLED_TRAIN.csv")
df = df.drop(columns=["product-category"])
df.to_csv("Hazards_LABELLED_TRAIN_onlyHazards.csv",index=False)
