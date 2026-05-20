import pandas as pd
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=(localdb)\\MSSQLLocalDB;"
    "DATABASE=OECDFDI;"
    "Trusted_Connection=yes;"
)

df = pd.read_sql("SELECT * FROM v_FDI_FINAL", conn)

df.head()