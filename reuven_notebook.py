import marimo

__generated_with = "0.20.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    from pandas import Series, DataFrame


    return DataFrame, np, pd


@app.cell
def _(DataFrame, np):
    np.random.seed(0)
    df = DataFrame(np.random.randint(0, 1000, [4,5]),
                  index=list('abcd'),
                  columns=list('vwxyz'))

    df
    return (df,)


@app.cell
def _(df):
    df.sum()
    return


@app.cell
def _(pd):
    filename = 'nyc_taxi_2025-11.parquet'

    taxi_df = pd.read_parquet(filename)

    taxi_df.describe()
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
