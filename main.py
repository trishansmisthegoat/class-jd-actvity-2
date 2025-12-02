import pandas as pd
import numpy as np
import sqlite3
database = 'suppliers2'
conn = sqlite3.connect(database)
print('opened data successfully')
df = pd.read_sql("""SELECT * FROM sqlite_master WHERE type= 'table';""", conn)
player_match = pd.read_sql("""SELECT * FROM Player_Match""", conn)
player_match.head()