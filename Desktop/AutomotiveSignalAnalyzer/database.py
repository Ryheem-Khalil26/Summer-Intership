import pandas as pd

def load_database():

    signals = pd.read_csv("signals.csv")

    database = {}

    for _, row in signals.iterrows():

        database[row["CAN_ID"]] = {
            "signal": row["Signal"],
            "factor": row["Factor"],
            "offset": row["Offset"],
            "unit": row["Unit"]
        }

    return database