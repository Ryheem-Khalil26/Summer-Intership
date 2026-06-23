def decode(trace, database):

    for _, row in trace.iterrows():

        can_id = row["CAN_ID"]
        raw = row["RawValue"]

        value = (
            raw * database[can_id]["factor"]
            + database[can_id]["offset"]
        )

        print(
            row["Time"],
            database[can_id]["signal"],
            "=",
            value,
            database[can_id]["unit"]
        )