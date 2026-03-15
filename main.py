import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


def load_data(file_path):
    """
    Load data from CSV file.
    """
    return pd.read_csv(file_path)


def main():
    """
    Main function to run the analysis.
    """