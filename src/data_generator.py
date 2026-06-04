"""
Data Generator Module
=====================
Generates synthetic customer dataset for segmentation analysis.
This module creates a realistic customer dataset with demographic and behavioral attributes.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

class CustomerDataGenerator:
    """Generate synthetic customer data for segmentation analysis."""
    
    def __init__(self, n_customers=1000, random_seed=42):
        """
        Initialize the data generator.
        
        Parameters:
        -----------
        n_customers : int
            Number of customers to generate (default: 1000)
        random_seed : int
            Random seed for reproducibility (default: 42)
        """
        self.n_customers = n_customers
        np.random.seed(random_seed)
    
    def generate_dataset(self):
        """
        Generate a complete customer dataset.
        
        Returns:
        --------
        pd.DataFrame
            DataFrame containing customer data with all required features
        """
        
        print(f"Generating synthetic data for {self.n_customers} customers...")
        
        data = {
            'Customer_ID': [f'CUST_{str(i).zfill(6)}' for i in range(1, self.n_customers + 1)],
            'Age': np.random.randint(18, 75, self.n_customers),
            'Gender': np.random.choice(['Male', 'Female'], self.n_customers),
            'Location': np.random.choice(
                ['North', 'South', 'East', 'West', 'Central'], 
                self.n_customers
            ),
            'Annual_Income': np.random.normal(50000, 30000, self.n_customers).astype(int),
            'Occupation': np.random.choice(
                ['Executive', 'Manager', 'Professional', 'Technician', 'Clerical', 
                 'Sales', 'Service', 'Farmer', 'Retired', 'Student'],
                self.n_customers
            ),
            'Purchase_Frequency': np.random.randint(1, 50, self.n_customers),
            'Avg_Transaction_Value': np.random.normal(150, 100, self.n_customers).astype(int),
            'Total_Spending': 0,  # Will be calculated
            'Product_Categories': [self.random_categories() for _ in range(self.n_customers)],
            'Last_Purchase_Date': [self.random_date() for _ in range(self.n_customers)]
        }
        
        # Calculate Total_Spending based on Purchase_Frequency and Avg_Transaction_Value
        data['Total_Spending'] = (
            data['Purchase_Frequency'] * data['Avg_Transaction_Value']
        )
        
        # Ensure no negative values
        data['Annual_Income'] = np.maximum(data['Annual_Income'], 20000)
        data['Avg_Transaction_Value'] = np.maximum(data['Avg_Transaction_Value'], 10)
        
        # Add some missing values (realistic scenario)
        df = pd.DataFrame(data)
        missing_indices = np.random.choice(df.index, size=int(0.02 * len(df)), replace=False)
        df.loc[missing_indices[:len(missing_indices)//3], 'Annual_Income'] = np.nan
        df.loc[missing_indices[len(missing_indices)//3:2*len(missing_indices)//3], 'Occupation'] = np.nan
        df.loc[missing_indices[2*len(missing_indices)//3:], 'Last_Purchase_Date'] = np.nan
        
        print(f"Dataset generated successfully with shape: {df.shape}")
        return df
    
    @staticmethod
    def random_categories():
        """Generate random product categories."""
        categories = ['Electronics', 'Clothing', 'Home', 'Sports', 'Beauty', 'Books', 'Toys']
        num_categories = np.random.randint(1, 4)
        return ', '.join(np.random.choice(categories, num_categories, replace=False))
    
    @staticmethod
    def random_date():
        """Generate random purchase date within last 2 years."""
        days_back = np.random.randint(0, 730)
        return (datetime.now() - timedelta(days=days_back)).date()


def create_sample_dataset(output_path='data/customer_data.csv', n_customers=1000):
    """
    Create and save a sample customer dataset.
    
    Parameters:
    -----------
    output_path : str
        Path where to save the CSV file
    n_customers : int
        Number of customers to generate
        
    Returns:
    --------
    pd.DataFrame
        Generated customer dataset
    """
    generator = CustomerDataGenerator(n_customers=n_customers)
    df = generator.generate_dataset()
    
    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"\nDataset saved to: {output_path}")
    
    return df


if __name__ == "__main__":
    # Generate sample dataset
    create_sample_dataset(n_customers=1000)
