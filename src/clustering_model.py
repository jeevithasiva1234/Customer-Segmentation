"""
Clustering Model Module
=======================
Implements K-Means clustering with elbow method and silhouette score analysis.
"""

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')


class KMeansSegmentation:
    """K-Means clustering for customer segmentation."""
    
    def __init__(self, df_scaled, n_init=10, random_state=42):
        """
        Initialize K-Means segmentation model.
        
        Parameters:
        -----------
        df_scaled : pd.DataFrame
            Preprocessed and scaled customer features
        n_init : int
            Number of times K-Means will run (default: 10)
        random_state : int
            Random seed for reproducibility (default: 42)
        """
        self.df_scaled = df_scaled.copy()
        # Remove Customer_ID from features
        self.X = df_scaled.drop('Customer_ID', axis=1).values
        self.customer_ids = df_scaled['Customer_ID'].values
        self.n_init = n_init
        self.random_state = random_state
        
        self.inertias = []
        self.silhouette_scores = []
        self.davies_bouldin_scores = []
        self.cluster_range = range(2, 11)
        self.optimal_k = None
        self.model = None
        self.labels = None
    
    def calculate_elbow_method(self):
        """
        Calculate inertia for different cluster numbers (Elbow Method).
        """
        print("=" * 60)
        print("CALCULATING ELBOW METHOD METRICS")
        print("=" * 60)
        
        for k in self.cluster_range:
            kmeans = KMeans(
                n_clusters=k,
                init='k-means++',
                n_init=self.n_init,
                random_state=self.random_state
            )
            kmeans.fit(self.X)
            self.inertias.append(kmeans.inertia_)
            print(f"K={k}: Inertia={kmeans.inertia_:.2f}")
        
        print("\nElbow method metrics calculated!")
    
    def calculate_silhouette_scores(self):
        """
        Calculate silhouette scores for different cluster numbers.
        """
        print("\n" + "=" * 60)
        print("CALCULATING SILHOUETTE SCORES")
        print("=" * 60)
        
        for k in self.cluster_range:
            kmeans = KMeans(
                n_clusters=k,
                init='k-means++',
                n_init=self.n_init,
                random_state=self.random_state
            )
            labels = kmeans.fit_predict(self.X)
            
            silhouette_avg = silhouette_score(self.X, labels)
            self.silhouette_scores.append(silhouette_avg)
            
            print(f"K={k}: Silhouette Score={silhouette_avg:.4f}")
        
        print("\nSilhouette scores calculated!")
    
    def calculate_davies_bouldin_scores(self):
        """
        Calculate Davies-Bouldin Index for different cluster numbers.
        (Lower is better)
        """
        print("\n" + "=" * 60)
        print("CALCULATING DAVIES-BOULDIN SCORES")
        print("=" * 60)
        
        for k in self.cluster_range:
            kmeans = KMeans(
                n_clusters=k,
                init='k-means++',
                n_init=self.n_init,
                random_state=self.random_state
            )
            labels = kmeans.fit_predict(self.X)
            
            db_score = davies_bouldin_score(self.X, labels)
            self.davies_bouldin_scores.append(db_score)
            
            print(f"K={k}: Davies-Bouldin Index={db_score:.4f}")
        
        print("\nDavies-Bouldin scores calculated!")
    
    def find_optimal_k(self, method='silhouette'):
        """
        Determine optimal number of clusters.
        
        Parameters:
        -----------
        method : str
            Method to use ('silhouette', 'elbow', or 'davies_bouldin')
            
        Returns:
        --------
        int
            Optimal number of clusters
        """
        print("\n" + "=" * 60)
        print("DETERMINING OPTIMAL NUMBER OF CLUSTERS")
        print("=" * 60)
        
        if method == 'silhouette':
            self.optimal_k = np.argmax(self.silhouette_scores) + 2
            print(f"Optimal K (Silhouette): {self.optimal_k}")
            
        elif method == 'elbow':
            # Simple elbow detection
            differences = np.diff(self.inertias)
            self.optimal_k = np.argmax(np.diff(differences)) + 3
            print(f"Optimal K (Elbow): {self.optimal_k}")
            
        elif method == 'davies_bouldin':
            self.optimal_k = np.argmin(self.davies_bouldin_scores) + 2
            print(f"Optimal K (Davies-Bouldin): {self.optimal_k}")
        
        return self.optimal_k
    
    def fit_final_model(self, k=None):
        """
        Fit the final K-Means model with optimal K.
        
        Parameters:
        -----------
        k : int
            Number of clusters (if None, uses optimal_k)
        """
        if k is None:
            k = self.optimal_k if self.optimal_k else 5
        
        print("\n" + "=" * 60)
        print(f"FITTING FINAL K-MEANS MODEL (K={k})")
        print("=" * 60)
        
        self.model = KMeans(
            n_clusters=k,
            init='k-means++',
            n_init=self.n_init,
            random_state=self.random_state
        )
        
        self.labels = self.model.fit_predict(self.X)
        
        # Calculate final metrics
        inertia = self.model.inertia_
        silhouette_avg = silhouette_score(self.X, self.labels)
        db_score = davies_bouldin_score(self.X, self.labels)
        
        print(f"Inertia: {inertia:.2f}")
        print(f"Silhouette Score: {silhouette_avg:.4f}")
        print(f"Davies-Bouldin Index: {db_score:.4f}")
        print(f"Number of clusters: {len(np.unique(self.labels))}")
        
        # Add cluster labels to dataframe
        self.df_scaled['Cluster'] = self.labels
    
    def get_cluster_distribution(self):
        """Get distribution of customers across clusters."""
        if self.labels is None:
            raise ValueError("Model not fitted yet. Call fit_final_model() first.")
        
        cluster_dist = pd.Series(self.labels).value_counts().sort_index()
        
        print("\n" + "=" * 60)
        print("CLUSTER DISTRIBUTION")
        print("=" * 60)
        for cluster, count in cluster_dist.items():
            percentage = (count / len(self.labels)) * 100
            print(f"Cluster {cluster}: {count} customers ({percentage:.2f}%)")
        
        return cluster_dist
    
    def get_cluster_centers(self, feature_names=None):
        """
        Get cluster centers in original scale.
        
        Returns:
        --------
        pd.DataFrame
            Cluster centers
        """
        if self.model is None:
            raise ValueError("Model not fitted yet.")
        
        centers = self.model.cluster_centers_
        
        if feature_names is None:
            feature_names = self.df_scaled.drop('Customer_ID', axis=1).columns
        
        # Ensure feature_names matches centers shape
        feature_names = feature_names[:centers.shape[1]]
        
        return pd.DataFrame(centers, columns=feature_names)
    
    def segmentation_summary(self):
        """Print complete segmentation summary."""
        print("\n" + "=" * 80)
        print("SEGMENTATION SUMMARY")
        print("=" * 80)
        
        self.get_cluster_distribution()
        
        print("\nCluster Centers (Scaled):")
        print(self.get_cluster_centers())
        
        return self.df_scaled
    
    def fit_and_evaluate(self):
        """Execute complete clustering pipeline."""
        print("\n" + "=" * 80)
        print("K-MEANS CLUSTERING PIPELINE")
        print("=" * 80)
        
        self.calculate_elbow_method()
        self.calculate_silhouette_scores()
        self.calculate_davies_bouldin_scores()
        
        self.find_optimal_k(method='silhouette')
        self.fit_final_model()
        
        return self.segmentation_summary()


def perform_clustering(df_scaled):
    """
    Perform K-Means clustering on preprocessed data.
    
    Parameters:
    -----------
    df_scaled : pd.DataFrame
        Preprocessed and scaled customer data
        
    Returns:
    --------
    tuple
        (clustered_dataframe, KMeansSegmentation object)
    """
    kmeans_seg = KMeansSegmentation(df_scaled)
    df_with_clusters = kmeans_seg.fit_and_evaluate()
    
    return df_with_clusters, kmeans_seg


if __name__ == "__main__":
    # Example usage
    from data_generator import create_sample_dataset
    from data_preprocessing import preprocess_data
    
    df = create_sample_dataset()
    df_scaled, df_processed, preprocessor = preprocess_data(df)
    df_with_clusters, kmeans_seg = perform_clustering(df_scaled)
    
    print(f"\nClustering complete!")
    print(f"Output shape: {df_with_clusters.shape}")
