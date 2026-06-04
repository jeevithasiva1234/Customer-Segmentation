"""
Data Preprocessing Module
==========================
Handles data cleaning, missing value imputation, encoding, and normalization.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')


class DataPreprocessor:
    """Handle data preprocessing for customer segmentation."""
    
    def __init__(self, df):
        """
        Initialize preprocessor with dataframe.
        
        Parameters:
        -----------
        df : pd.DataFrame
            Raw customer data
        """
        self.df = df.copy()
        self.df_original = df.copy()
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.numerical_features = []
        self.categorical_features = []
        self.preprocessing_report = {}
    
    def explore_data(self):
        """Provide initial data exploration report."""
        print("=" * 60)
        print("DATA EXPLORATION REPORT")
        print("=" * 60)
        print(f"\nDataset Shape: {self.df.shape}")
        print(f"\nData Types:\n{self.df.dtypes}")
        print(f"\nMissing Values:\n{self.df.isnull().sum()}")
        print(f"\nDuplicate Rows: {self.df.duplicated().sum()}")
        print(f"\nBasic Statistics:\n{self.df.describe()}")
        
        self.preprocessing_report['shape'] = self.df.shape
        self.preprocessing_report['missing_values'] = self.df.isnull().sum().to_dict()
        self.preprocessing_report['duplicates'] = self.df.duplicated().sum()
    
    def handle_missing_values(self):
        """Handle missing values in the dataset."""
        print("\n" + "=" * 60)
        print("HANDLING MISSING VALUES")
        print("=" * 60)
        
        # Identify missing values
        missing_cols = self.df.columns[self.df.isnull().any()].tolist()
        
        if missing_cols:
            print(f"\nColumns with missing values: {missing_cols}")
            
            for col in missing_cols:
                if self.df[col].dtype in ['float64', 'int64']:
                    # For numerical columns, use median
                    median_val = self.df[col].median()
                    self.df[col].fillna(median_val, inplace=True)
                    print(f"  - {col}: Filled with median ({median_val:.2f})")
                else:
                    # For categorical columns, use mode
                    mode_val = self.df[col].mode()[0]
                    self.df[col].fillna(mode_val, inplace=True)
                    print(f"  - {col}: Filled with mode ({mode_val})")
        else:
            print("No missing values found!")
    
    def remove_duplicates(self):
        """Remove duplicate rows."""
        print("\n" + "=" * 60)
        print("REMOVING DUPLICATES")
        print("=" * 60)
        
        initial_rows = len(self.df)
        self.df = self.df.drop_duplicates()
        removed_rows = initial_rows - len(self.df)
        
        print(f"Rows before: {initial_rows}")
        print(f"Rows after: {len(self.df)}")
        print(f"Duplicates removed: {removed_rows}")
    
    def handle_outliers(self, method='iqr', threshold=1.5):
        """
        Detect and handle outliers using IQR method.
        
        Parameters:
        -----------
        method : str
            Method to use ('iqr' or 'zscore')
        threshold : float
            Threshold for IQR method (default: 1.5)
        """
        print("\n" + "=" * 60)
        print("HANDLING OUTLIERS")
        print("=" * 60)
        
        numerical_cols = self.df.select_dtypes(include=[np.number]).columns
        outliers_detected = 0
        
        for col in numerical_cols:
            if method == 'iqr':
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                
                lower_bound = Q1 - threshold * IQR
                upper_bound = Q3 + threshold * IQR
                
                outlier_mask = (self.df[col] < lower_bound) | (self.df[col] > upper_bound)
                n_outliers = outlier_mask.sum()
                
                if n_outliers > 0:
                    # Cap outliers instead of removing
                    self.df.loc[self.df[col] < lower_bound, col] = lower_bound
                    self.df.loc[self.df[col] > upper_bound, col] = upper_bound
                    outliers_detected += n_outliers
                    print(f"  - {col}: {n_outliers} outliers capped")
        
        print(f"\nTotal outliers handled: {outliers_detected}")
    
    def encode_categorical(self):
        """Encode categorical variables using Label Encoding."""
        print("\n" + "=" * 60)
        print("ENCODING CATEGORICAL VARIABLES")
        print("=" * 60)
        
        categorical_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        # Remove Customer_ID and Product_Categories from encoding
        exclude_cols = ['Customer_ID', 'Product_Categories', 'Last_Purchase_Date']
        categorical_cols = [col for col in categorical_cols if col not in exclude_cols]
        
        self.categorical_features = categorical_cols
        
        for col in categorical_cols:
            le = LabelEncoder()
            self.df[col] = le.fit_transform(self.df[col])
            self.label_encoders[col] = le
            print(f"  - {col}: Encoded ({len(le.classes_)} classes)")
        
        # Drop Product_Categories and Last_Purchase_Date for clustering
        if 'Product_Categories' in self.df.columns:
            self.df = self.df.drop('Product_Categories', axis=1)
        
        if 'Last_Purchase_Date' in self.df.columns:
            # Convert date to days since last purchase
            self.df['Last_Purchase_Date'] = pd.to_datetime(self.df['Last_Purchase_Date'])
            self.df['Days_Since_Last_Purchase'] = self.df['Last_Purchase_Date'].apply(
                lambda x: (datetime.now().date() - x.date()).days if pd.notna(x) else 0
            )
            self.df = self.df.drop('Last_Purchase_Date', axis=1)
            print("  - Last_Purchase_Date: Converted to 'Days_Since_Last_Purchase'")
    
    def normalize_features(self):
        """Normalize numerical features using StandardScaler."""
        print("\n" + "=" * 60)
        print("NORMALIZING FEATURES")
        print("=" * 60)
        
        # Keep Customer_ID separate
        customer_id = self.df['Customer_ID'].copy()
        
        # Select numerical columns for scaling
        numerical_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        self.numerical_features = numerical_cols
        
        print(f"Features to normalize: {numerical_cols}")
        
        # Fit and transform
        scaled_features = self.scaler.fit_transform(self.df[numerical_cols])
        
        # Create new dataframe with scaled features
        self.df_scaled = pd.DataFrame(
            scaled_features,
            columns=numerical_cols
        )
        
        # Add Customer_ID back
        self.df_scaled.insert(0, 'Customer_ID', customer_id.values)
        
        print(f"\nNormalization complete!")
        print(f"Scaled data shape: {self.df_scaled.shape}")
    
    def preprocess(self):
        """Execute complete preprocessing pipeline."""
        print("\n" + "=" * 80)
        print("CUSTOMER DATA PREPROCESSING PIPELINE")
        print("=" * 80)
        
        self.explore_data()
        self.handle_missing_values()
        self.remove_duplicates()
        self.handle_outliers()
        self.encode_categorical()
        self.normalize_features()
        
        print("\n" + "=" * 80)
        print("PREPROCESSING COMPLETED SUCCESSFULLY")
        print("=" * 80)
        
        return self.df_scaled, self.df
    
    def get_preprocessing_summary(self):
        """Return summary of preprocessing steps."""
        return {
            'numerical_features': self.numerical_features,
            'categorical_features': self.categorical_features,
            'scaler': self.scaler,
            'label_encoders': self.label_encoders,
            'preprocessing_report': self.preprocessing_report
        }


def preprocess_data(df):
    """
    Preprocess customer data.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Raw customer data
        
    Returns:
    --------
    tuple
        (scaled_data, original_processed_data, preprocessor_object)
    """
    preprocessor = DataPreprocessor(df)
    df_scaled, df_processed = preprocessor.preprocess()
    
    return df_scaled, df_processed, preprocessor


if __name__ == "__main__":
    # Example usage
    from data_generator import create_sample_dataset
    
    df = create_sample_dataset()
    df_scaled, df_processed, preprocessor = preprocess_data(df)
    
    print(f"\nFinal processed data shape: {df_processed.shape}")
    print(f"Final scaled data shape: {df_scaled.shape}")
