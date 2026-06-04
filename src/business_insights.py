"""
Business Insights Module
========================
Generates business insights and marketing recommendations based on clusters.
"""

import pandas as pd
import numpy as np
import warnings

warnings.filterwarnings('ignore')


class BusinessInsights:
    """Generate business insights and marketing recommendations."""
    
    SEGMENT_NAMES = {
        0: 'Emerging Customers',
        1: 'Loyal Customers',
        2: 'High-Value Customers',
        3: 'Budget Customers',
        4: 'At-Risk Customers',
        5: 'Occasional Buyers',
        6: 'Premium Customers',
        7: 'New Customers'
    }
    
    def __init__(self, df_original, df_processed, df_clustered):
        """
        Initialize business insights analyzer.
        
        Parameters:
        -----------
        df_original : pd.DataFrame
            Original customer data
        df_processed : pd.DataFrame
            Processed customer data
        df_clustered : pd.DataFrame
            Data with cluster labels
        """
        self.df_original = df_original
        self.df_processed = df_processed
        self.df_clustered = df_clustered
        self.insights = {}
    
    def analyze_cluster_characteristics(self):
        """Analyze characteristics of each cluster."""
        print("=" * 80)
        print("CLUSTER CHARACTERISTICS ANALYSIS")
        print("=" * 80)
        
        cluster_summary = self.df_clustered.groupby('Cluster').agg({
            'Age': ['mean', 'std'],
            'Annual_Income': ['mean', 'std'],
            'Purchase_Frequency': ['mean', 'std'],
            'Avg_Transaction_Value': ['mean', 'std'],
            'Total_Spending': ['mean', 'sum'],
            'Customer_ID': 'count'
        }).round(2)
        
        print("\n" + cluster_summary.to_string())
        
        return cluster_summary
    
    def segment_profiles(self):
        """Create detailed profiles for each segment."""
        print("\n" + "=" * 80)
        print("SEGMENT PROFILES")
        print("=" * 80)
        
        for cluster in sorted(self.df_clustered['Cluster'].unique()):
            cluster_data = self.df_clustered[self.df_clustered['Cluster'] == cluster]
            
            print(f"\n{'='*60}")
            print(f"CLUSTER {cluster}")
            print(f"{'='*60}")
            
            # Basic statistics
            n_customers = len(cluster_data)
            avg_age = cluster_data['Age'].mean()
            avg_income = cluster_data['Annual_Income'].mean()
            avg_purchase_freq = cluster_data['Purchase_Frequency'].mean()
            avg_transaction = cluster_data['Avg_Transaction_Value'].mean()
            total_spending = cluster_data['Total_Spending'].sum()
            avg_spending = cluster_data['Total_Spending'].mean()
            
            print(f"Number of Customers: {n_customers:,}")
            print(f"Percentage of Total: {(n_customers/len(self.df_clustered)*100):.1f}%")
            print(f"\nDemographics:")
            print(f"  - Average Age: {avg_age:.1f} years")
            print(f"  - Average Annual Income: ${avg_income:,.0f}")
            
            print(f"\nBehavioral Metrics:")
            print(f"  - Purchase Frequency: {avg_purchase_freq:.1f} purchases")
            print(f"  - Avg Transaction Value: ${avg_transaction:,.0f}")
            print(f"  - Average Customer Spending: ${avg_spending:,.0f}")
            
            print(f"\nSegment Value:")
            print(f"  - Total Segment Revenue: ${total_spending:,.0f}")
            print(f"  - Revenue % of Total: {(total_spending/self.df_clustered['Total_Spending'].sum()*100):.1f}%")
            
            # Gender distribution
            gender_dist = cluster_data['Gender'].value_counts()
            print(f"\nGender Distribution:")
            for gender, count in gender_dist.items():
                print(f"  - {gender}: {(count/len(cluster_data)*100):.1f}%")
            
            # Top occupation
            if 'Occupation' in cluster_data.columns:
                top_occupation = cluster_data['Occupation'].mode()
                if len(top_occupation) > 0:
                    print(f"\nTop Occupation: {top_occupation[0]}")
            
            # Store insights
            self.insights[cluster] = {
                'n_customers': n_customers,
                'avg_age': avg_age,
                'avg_income': avg_income,
                'avg_purchase_freq': avg_purchase_freq,
                'avg_transaction': avg_transaction,
                'avg_spending': avg_spending,
                'total_spending': total_spending
            }
    
    def segment_naming(self):
        """Assign meaningful names to segments based on characteristics."""
        print("\n" + "=" * 80)
        print("SEGMENT NAMING & CLASSIFICATION")
        print("=" * 80)
        
        segment_names = {}
        
        for cluster in sorted(self.df_clustered['Cluster'].unique()):
            cluster_data = self.df_clustered[self.df_clustered['Cluster'] == cluster]
            
            avg_spending = cluster_data['Total_Spending'].mean()
            avg_freq = cluster_data['Purchase_Frequency'].mean()
            avg_income = cluster_data['Annual_Income'].mean()
            
            # Classify based on spending and frequency
            if avg_spending > self.df_clustered['Total_Spending'].quantile(0.75):
                if avg_freq > self.df_clustered['Purchase_Frequency'].median():
                    name = "High-Value Loyal Customers"
                else:
                    name = "High-Value Occasional Buyers"
            elif avg_spending < self.df_clustered['Total_Spending'].quantile(0.25):
                if avg_freq < self.df_clustered['Purchase_Frequency'].quantile(0.25):
                    name = "At-Risk Low-Engagement Customers"
                else:
                    name = "Price-Sensitive Frequent Buyers"
            else:
                if avg_freq > self.df_clustered['Purchase_Frequency'].quantile(0.75):
                    name = "Loyal Regular Customers"
                else:
                    name = "Moderate Occasional Buyers"
            
            segment_names[cluster] = name
            print(f"Cluster {cluster}: {name}")
        
        return segment_names
    
    def marketing_recommendations(self):
        """Generate marketing recommendations for each cluster."""
        print("\n" + "=" * 80)
        print("MARKETING RECOMMENDATIONS BY SEGMENT")
        print("=" * 80)
        
        recommendations = {}
        
        for cluster in sorted(self.df_clustered['Cluster'].unique()):
            cluster_data = self.df_clustered[self.df_clustered['Cluster'] == cluster]
            
            avg_spending = cluster_data['Total_Spending'].mean()
            avg_freq = cluster_data['Purchase_Frequency'].mean()
            avg_income = cluster_data['Annual_Income'].mean()
            
            print(f"\n{'='*60}")
            print(f"CLUSTER {cluster} - MARKETING STRATEGY")
            print(f"{'='*60}")
            
            # Determine strategy based on characteristics
            if avg_spending > self.df_clustered['Total_Spending'].quantile(0.75):
                print("\n🎯 TARGET SEGMENT: VIP/Premium Customers")
                print("\nStrategy:")
                print("  1. RETENTION FOCUS")
                print("     • Implement exclusive loyalty program with premium benefits")
                print("     • Offer early access to new products/sales")
                print("     • Provide dedicated customer service")
                print("     • Personal shopping recommendations")
                
                print("\n  2. VALUE MAXIMIZATION")
                print("     • Premium tier membership incentives")
                print("     • Exclusive events and product launches")
                print("     • Higher rewards/cashback on purchases")
                print("     • Concierge-level support")
                
                print("\n  3. COMMUNICATION")
                print("     • Personalized email campaigns")
                print("     • Phone/SMS outreach for special offers")
                print("     • VIP event invitations")
                print("     • Monthly exclusive offers")
                
                recommendations[cluster] = "VIP Retention & Exclusive Benefits"
                
            elif avg_spending < self.df_clustered['Total_Spending'].quantile(0.25):
                print("\n⚠️  TARGET SEGMENT: Budget/At-Risk Customers")
                print("\nStrategy:")
                print("  1. WIN-BACK CAMPAIGN")
                print("     • Special re-engagement offers")
                print("     • Discount coupons and promotional bundles")
                print("     • Survey to understand barriers to purchase")
                print("     • Win-back email sequences")
                
                print("\n  2. VALUE PROPOSITION")
                print("     • Highlight budget-friendly options")
                print("     • Bundle deals and package offers")
                print("     • Price-match guarantees")
                print("     • Free shipping thresholds")
                
                print("\n  3. RETENTION TACTICS")
                print("     • Subscription discounts")
                print("     • Referral bonus programs")
                print("     • Seasonal sale alerts")
                print("     • Loyalty points on low-spend purchases")
                
                recommendations[cluster] = "Budget-Friendly & Win-Back"
                
            else:
                print("\n📈 TARGET SEGMENT: Growth Potential Customers")
                print("\nStrategy:")
                print("  1. ENGAGEMENT ENHANCEMENT")
                print("     • Cross-sell and upsell campaigns")
                print("     • Product recommendations based on purchase history")
                print("     • Educational content about new offerings")
                print("     • Seasonal promotional campaigns")
                
                print("\n  2. FREQUENCY IMPROVEMENT")
                print("     • Incentivize repeat purchases")
                print("     • Time-based promotional offers")
                print("     • Product recall campaigns")
                print("     • Exclusive member-only deals")
                
                print("\n  3. COMMUNICATION")
                print("     • Targeted email marketing")
                print("     • Social media engagement")
                print("     • SMS promotional alerts")
                print("     • Personalized product recommendations")
                
                recommendations[cluster] = "Growth & Engagement Focus"
            
            print(f"\n📊 KEY METRICS TO MONITOR:")
            print(f"     • Customer Lifetime Value (CLV)")
            print(f"     • Repeat Purchase Rate")
            print(f"     • Average Order Value (AOV)")
            print(f"     • Customer Acquisition Cost (CAC)")
            print(f"     • Churn Rate")
        
        return recommendations
    
    def generate_report(self, output_file='reports/business_insights.txt'):
        """Generate comprehensive business insights report."""
        print("\n" + "=" * 80)
        print("GENERATING BUSINESS INSIGHTS REPORT")
        print("=" * 80)
        
        with open(output_file, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("CUSTOMER SEGMENTATION - BUSINESS INSIGHTS REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            # Executive Summary
            f.write("EXECUTIVE SUMMARY\n")
            f.write("-" * 80 + "\n")
            f.write(f"Total Customers Analyzed: {len(self.df_clustered):,}\n")
            f.write(f"Number of Segments: {self.df_clustered['Cluster'].nunique()}\n")
            f.write(f"Total Customer Value: ${self.df_clustered['Total_Spending'].sum():,.0f}\n\n")
            
            # Cluster summaries
            f.write("SEGMENT SUMMARIES\n")
            f.write("-" * 80 + "\n")
            for cluster in sorted(self.df_clustered['Cluster'].unique()):
                cluster_data = self.df_clustered[self.df_clustered['Cluster'] == cluster]
                f.write(f"\nSegment {cluster}:\n")
                f.write(f"  Customers: {len(cluster_data)}\n")
                f.write(f"  Avg Spending: ${cluster_data['Total_Spending'].mean():,.0f}\n")
                f.write(f"  Revenue: ${cluster_data['Total_Spending'].sum():,.0f}\n")
            
            f.write("\n" + "=" * 80 + "\n")
            f.write("Report generated successfully!\n")
        
        print(f"✓ Report saved to: {output_file}")
    
    def generate_insights(self):
        """Execute complete insights analysis."""
        print("\n" + "=" * 80)
        print("BUSINESS INSIGHTS ANALYSIS")
        print("=" * 80)
        
        self.analyze_cluster_characteristics()
        self.segment_profiles()
        self.segment_naming()
        self.marketing_recommendations()
        self.generate_report()
        
        print("\n✓ Business insights analysis complete!")


def analyze_business_insights(df_original, df_processed, df_clustered):
    """
    Analyze business insights from clustered data.
    
    Parameters:
    -----------
    df_original : pd.DataFrame
        Original data
    df_processed : pd.DataFrame
        Processed data
    df_clustered : pd.DataFrame
        Data with cluster labels
    """
    insights = BusinessInsights(df_original, df_processed, df_clustered)
    insights.generate_insights()
    
    return insights


if __name__ == "__main__":
    pass
