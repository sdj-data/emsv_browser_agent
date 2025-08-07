#!/usr/bin/env python3
"""
Script to read keywords from CSV file and display them in a pandas DataFrame
"""

import pandas as pd
import os
from pathlib import Path


def read_keywords_csv(file_path: str = "keywords.csv") -> pd.DataFrame:
    """
    Read keywords from CSV file and return as pandas DataFrame
    
    Args:
        file_path (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: DataFrame containing the keywords
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        
        # Read the CSV file
        # The file appears to have no header, so we'll add one
        df = pd.read_csv(file_path, header=None, names=['keywords'])
        
        print(f"Successfully loaded {len(df)} keywords from {file_path}")
        return df
        
    except Exception as e:
        print(f"Error reading CSV file: {str(e)}")
        return pd.DataFrame()


def main():
    """Main function to read and display keywords"""
    
    # Get the current script directory (project root)
    current_dir = Path(__file__).parent
    csv_file_path = current_dir / "keywords.csv"
    
    print("=" * 50)
    print("KEYWORDS CSV READER")
    print("=" * 50)
    
    # Read the keywords CSV file
    keywords_df = read_keywords_csv(csv_file_path)
    
    if not keywords_df.empty:
        print(f"\nDataFrame shape: {keywords_df.shape}")
        print(f"Columns: {list(keywords_df.columns)}")
        print("\nKeywords DataFrame:")
        print("-" * 30)
        print(keywords_df)
        
        print(f"\nDataFrame Info:")
        print("-" * 20)
        print(keywords_df.info())
        
        print(f"\nFirst 5 keywords:")
        print("-" * 20)
        print(keywords_df.head())
        
        print(f"\nUnique keywords count: {keywords_df['keywords'].nunique()}")
        
        # Show some basic statistics
        print(f"\nKeyword length statistics:")
        print("-" * 30)
        keywords_df['keyword_length'] = keywords_df['keywords'].str.len()
        print(keywords_df['keyword_length'].describe())
        
        # Display keywords as a list
        print(f"\nAll keywords as list:")
        print("-" * 25)
        keywords_list = keywords_df['keywords'].tolist()
        for i, keyword in enumerate(keywords_list, 1):
            print(f"{i:2d}. {keyword}")
            
    else:
        print("No keywords found or error occurred while reading the file.")


if __name__ == "__main__":
    main()