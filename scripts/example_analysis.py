"""
Example Sports Science Data Analysis Script

This script demonstrates basic data analysis techniques for sports science.
You can modify this script to work with your own data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Set visualization style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")


def load_data(file_path):
    """
    Load data from CSV file.
    
    Parameters:
    -----------
    file_path : str
        Path to the CSV file
        
    Returns:
    --------
    pd.DataFrame
        Loaded dataframe
    """
    try:
        df = pd.read_csv(file_path)
        print(f"Data loaded successfully. Shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None


def basic_statistics(df):
    """
    Print basic statistics for numerical columns.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    """
    print("\n" + "="*50)
    print("BASIC STATISTICS")
    print("="*50)
    print(df.describe())


def correlation_analysis(df, columns=None):
    """
    Perform correlation analysis on specified columns.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    columns : list, optional
        List of column names to analyze. If None, uses all numerical columns.
    """
    if columns is None:
        columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    corr_matrix = df[columns].corr()
    
    plt.figure(figsize=(12, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title('Correlation Matrix')
    plt.tight_layout()
    plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
    print("\nCorrelation matrix saved as 'correlation_matrix.png'")
    plt.show()


def performance_comparison(df, group_col, metric_col):
    """
    Compare performance metrics across groups.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Input dataframe
    group_col : str
        Column name for grouping
    metric_col : str
        Column name for the metric to compare
    """
    grouped = df.groupby(group_col)[metric_col].agg(['mean', 'std', 'count'])
    print(f"\nPerformance Comparison by {group_col}:")
    print(grouped)
    
    # Create box plot
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x=group_col, y=metric_col)
    plt.title(f'{metric_col} by {group_col}')
    plt.tight_layout()
    plt.savefig(f'{metric_col}_by_{group_col}.png', dpi=300, bbox_inches='tight')
    plt.show()


def main():
    """
    Main function to run the analysis.
    """
    print("Sports Science Data Analysis")
    print("="*50)
    
    # Example: Create sample data if no file is provided
    # Replace this with your actual data loading
    print("\nCreating sample data for demonstration...")
    np.random.seed(42)
    
    n_athletes = 50
    data = {
        'athlete_id': range(1, n_athletes + 1),
        'age': np.random.randint(18, 35, n_athletes),
        'height_cm': np.random.normal(175, 10, n_athletes).round(1),
        'weight_kg': np.random.normal(75, 12, n_athletes).round(1),
        'vo2_max': np.random.normal(50, 8, n_athletes).round(1),
        'sprint_time_100m': np.random.normal(12.5, 1.2, n_athletes).round(2),
        'vertical_jump_cm': np.random.normal(65, 10, n_athletes).round(1),
        'training_hours_per_week': np.random.randint(8, 25, n_athletes),
    }
    
    df = pd.DataFrame(data)
    df['bmi'] = (df['weight_kg'] / (df['height_cm'] / 100) ** 2).round(2)
    
    # Run analyses
    basic_statistics(df)
    
    # Correlation analysis
    correlation_cols = ['age', 'height_cm', 'weight_kg', 'vo2_max', 
                       'sprint_time_100m', 'vertical_jump_cm', 'bmi']
    correlation_analysis(df, correlation_cols)
    
    print("\nAnalysis complete!")


if __name__ == "__main__":
    main()



