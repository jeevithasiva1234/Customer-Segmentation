"""
Visualization Module
====================
Creates comprehensive visualizations for EDA and clustering analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
import warnings

warnings.filterwarnings('ignore')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10


class Visualizer:
    """Handle all visualization tasks."""
    
    def __init__(self, df_original, df_processed, df_clustered, preprocessor, kmeans_seg):
        """
        Initialize visualizer.
        
        Parameters:
        -----------
        df_original : pd.DataFrame
            Original customer data
        df_processed : pd.DataFrame
            Processed customer data
        df_clustered : pd.DataFrame
            Data with cluster labels
        preprocessor : DataPreprocessor
            Preprocessor object with feature information
        kmeans_seg : KMeansSegmentation
            K-Means segmentation object
        """
        self.df_original = df_original
        self.df_processed = df_processed
        self.df_clustered = df_clustered
        self.preprocessor = preprocessor
        self.kmeans_seg = kmeans_seg
        self.output_dir = 'outputs/'
    
    def plot_elbow_method(self):
        """Plot Elbow Method curve."""
        plt.figure(figsize=(10, 6))
        plt.plot(self.kmeans_seg.cluster_range, self.kmeans_seg.inertias, 'bo-', linewidth=2, markersize=8)
        plt.xlabel('Number of Clusters (K)', fontsize=12, fontweight='bold')
        plt.ylabel('Inertia', fontsize=12, fontweight='bold')
        plt.title('Elbow Method for Optimal K', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.xticks(self.kmeans_seg.cluster_range)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}01_elbow_method.png', dpi=300, bbox_inches='tight')
        print("✓ Elbow Method plot saved")
        plt.close()
    
    def plot_silhouette_scores(self):
        """Plot Silhouette Score curve."""
        plt.figure(figsize=(10, 6))
        plt.plot(self.kmeans_seg.cluster_range, self.kmeans_seg.silhouette_scores, 'go-', linewidth=2, markersize=8)
        optimal_k = self.kmeans_seg.optimal_k
        plt.axvline(x=optimal_k, color='r', linestyle='--', label=f'Optimal K={optimal_k}')
        plt.xlabel('Number of Clusters (K)', fontsize=12, fontweight='bold')
        plt.ylabel('Silhouette Score', fontsize=12, fontweight='bold')
        plt.title('Silhouette Score Analysis', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.xticks(self.kmeans_seg.cluster_range)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}02_silhouette_scores.png', dpi=300, bbox_inches='tight')
        print("✓ Silhouette Scores plot saved")
        plt.close()
    
    def plot_davies_bouldin_scores(self):
        """Plot Davies-Bouldin Index curve."""
        plt.figure(figsize=(10, 6))
        plt.plot(self.kmeans_seg.cluster_range, self.kmeans_seg.davies_bouldin_scores, 'ro-', linewidth=2, markersize=8)
        optimal_k = self.kmeans_seg.optimal_k
        plt.axvline(x=optimal_k, color='g', linestyle='--', label=f'Optimal K={optimal_k}')
        plt.xlabel('Number of Clusters (K)', fontsize=12, fontweight='bold')
        plt.ylabel('Davies-Bouldin Index', fontsize=12, fontweight='bold')
        plt.title('Davies-Bouldin Index Analysis (Lower is Better)', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.xticks(self.kmeans_seg.cluster_range)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}03_davies_bouldin_scores.png', dpi=300, bbox_inches='tight')
        print("✓ Davies-Bouldin Scores plot saved")
        plt.close()
    
    def plot_cluster_distribution(self):
        """Plot cluster distribution."""
        cluster_counts = self.df_clustered['Cluster'].value_counts().sort_index()
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Bar plot
        cluster_counts.plot(kind='bar', ax=axes[0], color='skyblue', edgecolor='black')
        axes[0].set_xlabel('Cluster', fontsize=12, fontweight='bold')
        axes[0].set_ylabel('Number of Customers', fontsize=12, fontweight='bold')
        axes[0].set_title('Customer Distribution by Cluster', fontsize=13, fontweight='bold')
        axes[0].grid(True, alpha=0.3, axis='y')
        
        # Pie chart
        colors = plt.cm.Set3(np.linspace(0, 1, len(cluster_counts)))
        axes[1].pie(cluster_counts, labels=[f'Cluster {i}' for i in cluster_counts.index],
                    autopct='%1.1f%%', colors=colors, startangle=90)
        axes[1].set_title('Customer Distribution %', fontsize=13, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}04_cluster_distribution.png', dpi=300, bbox_inches='tight')
        print("✓ Cluster distribution plot saved")
        plt.close()
    
    def plot_pca_clusters(self):
        """Plot clusters using PCA for 2D visualization."""
        # Extract features for PCA (exclude Customer_ID and Cluster)
        X = self.df_clustered.drop(['Customer_ID', 'Cluster'], axis=1).values
        
        # Apply PCA
        pca = PCA(n_components=2)
        X_pca = pca.fit_transform(X)
        
        plt.figure(figsize=(12, 8))
        
        clusters = self.df_clustered['Cluster'].values
        unique_clusters = np.unique(clusters)
        colors = plt.cm.Set2(np.linspace(0, 1, len(unique_clusters)))
        
        for cluster, color in zip(unique_clusters, colors):
            mask = clusters == cluster
            plt.scatter(X_pca[mask, 0], X_pca[mask, 1], label=f'Cluster {cluster}',
                       color=color, s=60, alpha=0.6, edgecolors='black', linewidth=0.5)
        
        plt.xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.1%} variance)', fontsize=12, fontweight='bold')
        plt.ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.1%} variance)', fontsize=12, fontweight='bold')
        plt.title('Customer Clusters (PCA 2D Visualization)', fontsize=14, fontweight='bold')
        plt.legend(loc='best')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}05_pca_clusters.png', dpi=300, bbox_inches='tight')
        print("✓ PCA clusters plot saved")
        plt.close()
    
    def plot_demographic_analysis(self):
        """Plot demographic characteristics by cluster."""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Age distribution by cluster
        self.df_clustered.boxplot(column='Age', by='Cluster', ax=axes[0, 0])
        axes[0, 0].set_title('Age Distribution by Cluster', fontweight='bold')
        axes[0, 0].set_xlabel('Cluster')
        axes[0, 0].set_ylabel('Age')
        
        # Income distribution by cluster
        self.df_clustered.boxplot(column='Annual_Income', by='Cluster', ax=axes[0, 1])
        axes[0, 1].set_title('Annual Income Distribution by Cluster', fontweight='bold')
        axes[0, 1].set_xlabel('Cluster')
        axes[0, 1].set_ylabel('Annual Income')
        
        # Gender distribution by cluster
        gender_cluster = pd.crosstab(self.df_clustered['Cluster'], self.df_clustered['Gender'])
        gender_cluster.plot(kind='bar', ax=axes[1, 0], color=['#FF69B4', '#4169E1'])
        axes[1, 0].set_title('Gender Distribution by Cluster', fontweight='bold')
        axes[1, 0].set_xlabel('Cluster')
        axes[1, 0].set_ylabel('Count')
        axes[1, 0].legend(title='Gender')
        
        # Location distribution by cluster
        location_cluster = pd.crosstab(self.df_clustered['Cluster'], self.df_clustered['Location'])
        location_cluster.plot(kind='bar', ax=axes[1, 1])
        axes[1, 1].set_title('Location Distribution by Cluster', fontweight='bold')
        axes[1, 1].set_xlabel('Cluster')
        axes[1, 1].set_ylabel('Count')
        axes[1, 1].legend(title='Location', bbox_to_anchor=(1.05, 1), loc='upper left')
        
        plt.suptitle('Demographic Analysis by Cluster', fontsize=15, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}06_demographic_analysis.png', dpi=300, bbox_inches='tight')
        print("✓ Demographic analysis plot saved")
        plt.close()
    
    def plot_spending_patterns(self):
        """Plot spending patterns by cluster."""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Purchase Frequency by cluster
        self.df_clustered.boxplot(column='Purchase_Frequency', by='Cluster', ax=axes[0, 0])
        axes[0, 0].set_title('Purchase Frequency by Cluster', fontweight='bold')
        axes[0, 0].set_xlabel('Cluster')
        axes[0, 0].set_ylabel('Purchase Frequency')
        
        # Average Transaction Value by cluster
        self.df_clustered.boxplot(column='Avg_Transaction_Value', by='Cluster', ax=axes[0, 1])
        axes[0, 1].set_title('Avg Transaction Value by Cluster', fontweight='bold')
        axes[0, 1].set_xlabel('Cluster')
        axes[0, 1].set_ylabel('Avg Transaction Value')
        
        # Total Spending by cluster
        self.df_clustered.boxplot(column='Total_Spending', by='Cluster', ax=axes[1, 0])
        axes[1, 0].set_title('Total Spending by Cluster', fontweight='bold')
        axes[1, 0].set_xlabel('Cluster')
        axes[1, 0].set_ylabel('Total Spending')
        
        # Average spending per customer by cluster
        avg_spending = self.df_clustered.groupby('Cluster')['Total_Spending'].mean().sort_values(ascending=False)
        avg_spending.plot(kind='bar', ax=axes[1, 1], color='coral', edgecolor='black')
        axes[1, 1].set_title('Average Customer Spending by Cluster', fontweight='bold')
        axes[1, 1].set_xlabel('Cluster')
        axes[1, 1].set_ylabel('Average Total Spending')
        axes[1, 1].tick_params(axis='x', rotation=0)
        
        plt.suptitle('Spending Patterns by Cluster', fontsize=15, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}07_spending_patterns.png', dpi=300, bbox_inches='tight')
        print("✓ Spending patterns plot saved")
        plt.close()
    
    def plot_revenue_contribution(self):
        """Plot revenue contribution by segment."""
        revenue_by_cluster = self.df_clustered.groupby('Cluster')['Total_Spending'].sum().sort_values(ascending=False)
        total_revenue = revenue_by_cluster.sum()
        revenue_pct = (revenue_by_cluster / total_revenue * 100).round(2)
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Bar plot
        revenue_by_cluster.plot(kind='bar', ax=axes[0], color='lightgreen', edgecolor='black')
        axes[0].set_xlabel('Cluster', fontsize=12, fontweight='bold')
        axes[0].set_ylabel('Total Revenue', fontsize=12, fontweight='bold')
        axes[0].set_title('Revenue Contribution by Cluster', fontsize=13, fontweight='bold')
        axes[0].grid(True, alpha=0.3, axis='y')
        axes[0].tick_params(axis='x', rotation=0)
        
        # Pie chart
        colors = plt.cm.Pastel1(np.linspace(0, 1, len(revenue_by_cluster)))
        axes[1].pie(revenue_by_cluster, labels=[f'Cluster {i}\n({revenue_pct[i]}%)' 
                                                 for i in revenue_by_cluster.index],
                   autopct='$%1.0f', colors=colors, startangle=90)
        axes[1].set_title('Revenue Distribution %', fontsize=13, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}08_revenue_contribution.png', dpi=300, bbox_inches='tight')
        print("✓ Revenue contribution plot saved")
        plt.close()
    
    def generate_all_visualizations(self):
        """Generate all visualizations."""
        print("\n" + "=" * 60)
        print("GENERATING VISUALIZATIONS")
        print("=" * 60)
        
        self.plot_elbow_method()
        self.plot_silhouette_scores()
        self.plot_davies_bouldin_scores()
        self.plot_cluster_distribution()
        self.plot_pca_clusters()
        self.plot_demographic_analysis()
        self.plot_spending_patterns()
        self.plot_revenue_contribution()
        
        print("\n✓ All visualizations generated successfully!")


def create_visualizations(df_original, df_processed, df_clustered, preprocessor, kmeans_seg):
    """
    Create all visualizations.
    
    Parameters:
    -----------
    df_original : pd.DataFrame
        Original data
    df_processed : pd.DataFrame
        Processed data
    df_clustered : pd.DataFrame
        Data with cluster labels
    preprocessor : DataPreprocessor
        Preprocessor object
    kmeans_seg : KMeansSegmentation
        K-Means object
    """
    visualizer = Visualizer(df_original, df_processed, df_clustered, preprocessor, kmeans_seg)
    visualizer.generate_all_visualizations()


if __name__ == "__main__":
    pass
