import numpy as np
import pandas as pd

def calculate_unique(data, variable):
    """Calculate the number and proportion of unique responses in a DataFrame column.

    Parameters
    ----------
    data : pandas.DataFrame
        DataFrame containing the data to summarize.
    variable : str
        Name of the column in `data` to summarize.

    Returns
    -------
    num_unique : int
        Number of unique responses in the specified column.
    num_total : int
        Total number of responses in the specified column.
    prop_unique : float
        Proportion of unique responses (`num_unique / num_total`).
    """
    num_unique = data[variable].nunique()
    num_total = len(data[variable])
    return num_unique, num_total, (num_unique/num_total)


def calculate_common(dataset, column):
    """Find the most common value and its frequency in a DataFrame column.

    Parameters
    ----------
    dataset : pandas.DataFrame
        DataFrame containing the data to analyze.
    column : str
        Name of the column in `dataset` to find the most common value for.

    Returns
    -------
    tuple
        A tuple containing `(most_common_item, count)`, where `most_common_item`
        is the value that appears most frequently and `count` is its frequency.
    """
    counts = dataset[column].value_counts()
    return (counts.index[0], int(counts.iloc[0]))


def split_dataset(dataset, n_split=3):
    """Randomly shuffle and split a DataFrame into a list of smaller DataFrames.

    Parameters
    ----------
    dataset : pandas.DataFrame
        DataFrame to be randomly shuffled and split.
    n_split : int, optional
        Number of subsets to split the DataFrame into (default is 3).

    Returns
    -------
    result : list of pandas.DataFrame
        A list containing `n_split` randomly sampled subsets of `dataset`.
    """
    shuffled = dataset.sample(frac=1, replace=False)
    result = np.array_split(shuffled, n_split)
    return result
