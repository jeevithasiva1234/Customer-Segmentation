"""
Main Pipeline Module
====================
Orchestrates the complete customer segmentation pipeline.
"""

import os
import sys
import pandas as pd
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from data_generator import create_sample_dataset
from data_preprocessing import preprocess_data
from clustering_model import perform_clustering
from visualization import create_visualizations
from business_insights import analyze_business_insights


def create_directories():
    """Create necessary directories."""
    directories = ['data', 'outputs', 'reports']
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    print("✓ Directories created/verified")


def main():
    """Execute the complete customer segmentation pipeline."""
    
    print("\n" + "=" * 80)
    print("CUSTOMER SEGMENTATION USING K-MEANS CLUSTERING")
    print("=" * 80)
    
    # Step 0: Create directories
    print("\n[STEP 0] Setting up directories...")
    create_directories()
    
    # Step 1: Generate or load data
    print("\n[STEP 1] Generating customer dataset...")
    if os.path.exists('data/customer_data.csv'):
        print("Loading existing customer data...")
        df_original = pd.read_csv('data/customer_data.csv')
    else:
        df_original = create_sample_dataset(output_path='data/customer_data.csv', n_customers=1000)
    
    # Step 2: Data Preprocessing
    print("\n[STEP 2] Preprocessing data...")
    df_scaled, df_processed, preprocessor = preprocess_data(df_original)
    
    # Save preprocessed data
    df_scaled.to_csv('data/customer_data_scaled.csv', index=False)
    df_processed.to_csv('data/customer_data_processed.csv', index=False)
    print("✓ Preprocessed data saved")
    
    # Step 3: Clustering
    print("\n[STEP 3] Performing K-Means clustering...")
    df_clustered, kmeans_seg = perform_clustering(df_scaled)
    
    # Save clustered data
    df_clustered.to_csv('data/customer_data_clustered.csv', index=False)
    print("✓ Clustered data saved")
    
    # Step 4: Visualization
    print("\n[STEP 4] Creating visualizations...")
    create_visualizations(df_original, df_processed, df_clustered, preprocessor, kmeans_seg)
    
    # Step 5: Business Insights
    print("\n[STEP 5] Generating business insights...")
    analyze_business_insights(df_original, df_processed, df_clustered)
    
    # Final Summary
    print("\n" + "=" * 80)
    print("PIPELINE EXECUTION COMPLETED SUCCESSFULLY!")
    print("=" * 80)
    
    print("\n📊 OUTPUT FILES:")
    print("   Data:")
    print("   - data/customer_data.csv (Original data)")
    print("   - data/customer_data_processed.csv (Processed data)")
    print("   - data/customer_data_scaled.csv (Normalized data)")
    print("   - data/customer_data_clustered.csv (Data with cluster assignments)")
    
    print("\n   Visualizations (in outputs/ folder):")
    print("   - 01_elbow_method.png")
    print("   - 02_silhouette_scores.png")
    print("   - 03_davies_bouldin_scores.png")
    print("   - 04_cluster_distribution.png")
    print("   - 05_pca_clusters.png")
    print("   - 06_demographic_analysis.png")
    print("   - 07_spending_patterns.png")
    print("   - 08_revenue_contribution.png")
    
    print("\n   Reports (in reports/ folder):")
    print("   - business_insights.txt")
    
    print("\n" + "=" * 80)
    
    return df_original, df_processed, df_clustered, kmeans_seg, preprocessor


if __name__ == "__main__":
    df_original, df_processed, df_clustered, kmeans_seg, preprocessor = main()
