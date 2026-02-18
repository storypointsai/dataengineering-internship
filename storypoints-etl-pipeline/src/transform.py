import pandas as pd


def standardize_columns(df):
    df.columns = df.columns.str.lower().str.strip()
    return df


def convert_timestamp(df, column):
    df[column] = pd.to_datetime(df[column], utc=True)
    return df


def deduplicate(df):
    return df.drop_duplicates()


def enrich_transactions(df, rates):

    def convert(row):
        currency = row["currency"]
        amount = row["amount"]

        if currency == "USD":
            return amount

        rate = rates.get(currency)

        if rate:
            return amount / rate

        return None

    df["amount_in_usd"] = df.apply(convert, axis=1)

    return df
