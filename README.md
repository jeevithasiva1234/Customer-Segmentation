# Customer Segmentation Using K-Means Clustering

## 📋 Project Overview

This project implements a comprehensive **Customer Segmentation System** using K-Means clustering to identify distinct customer groups based on demographic and behavioral characteristics. The system provides actionable business insights and targeted marketing recommendations for each customer segment.

## 🎯 Objectives

- Identify distinct customer segments based on purchasing behavior and demographics
- Determine optimal number of clusters using statistical methods
- Generate business insights and marketing recommendations
- Create interactive visualizations for stakeholder presentations
- Support data-driven decision-making for targeted marketing campaigns

## 📊 Dataset Features

The system analyzes customers using the following attributes:

**Demographic Information:**
- Customer ID
- Age
- Gender
- Location
- Annual Income
- Occupation

**Behavioral Metrics:**
- Purchase Frequency
- Average Transaction Value
- Total Spending
- Product Categories Purchased
- Last Purchase Date

## 🏗️ Project Structure

```
Customer Segmentation/
├── data/                          # Data directory
│   ├── customer_data.csv          # Original dataset
│   ├── customer_data_processed.csv # Processed data
│   ├── customer_data_scaled.csv   # Normalized data
│   └── customer_data_clustered.csv # Final clustered data
│
├── src/                           # Source code
│   ├── data_generator.py          # Synthetic data generation
│   ├── data_preprocessing.py      # Data cleaning & preprocessing
│   ├── clustering_model.py        # K-Means implementation
│   ├── visualization.py           # Visualization functions
│   ├── business_insights.py       # Insights & recommendations
│   └── main.py                    # Pipeline orchestration
│
├── notebooks/                     # Jupyter notebooks
│   └── customer_segmentation_analysis.ipynb
│
├── outputs/                       # Generated visualizations
│   ├── 01_elbow_method.png
│   ├── 02_silhouette_scores.png
│   ├── 03_davies_bouldin_scores.png
│   ├── 04_cluster_distribution.png
│   ├── 05_pca_clusters.png
│   ├── 06_demographic_analysis.png
│   ├── 07_spending_patterns.png
│   ├── 08_revenue_contribution.png
│   └── 09_conversion_opportunities.png
│
├── reports/                       # Generated reports
│   └── business_insights.txt
│
├── dashboards/                    # Power BI files (to be created)
│
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "d:\Customer Segmentation"
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # or
   source venv/bin/activate      # On macOS/Linux
   ```

3. **Install required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Usage

### Run the Complete Pipeline

Execute the entire customer segmentation pipeline:

```bash
python src/main.py
```

This will:
1. Generate or load customer data
2. Preprocess and clean the data
3. Apply K-Means clustering
4. Generate visualizations
5. Create business insights report

### Run Individual Components

**1. Generate Sample Data:**
```python
from src.data_generator import create_sample_dataset
df = create_sample_dataset(n_customers=1000)
```

**2. Preprocess Data:**
```python
from src.data_preprocessing import preprocess_data
df_scaled, df_processed, preprocessor = preprocess_data(df)
```

**3. Perform Clustering:**
```python
from src.clustering_model import perform_clustering
df_clustered, kmeans_seg = perform_clustering(df_scaled)
```

**4. Create Visualizations:**
```python
from src.visualization import create_visualizations
create_visualizations(df_original, df_processed, df_clustered, preprocessor, kmeans_seg)
```

**5. Generate Insights:**
```python
from src.business_insights import analyze_business_insights
analyze_business_insights(df_original, df_processed, df_clustered)
```

## 🔍 Project Tasks Completed

### ✅ Data Management
- [x] Import and clean dataset
- [x] Handle missing values
- [x] Remove duplicates
- [x] Manage outliers

### ✅ Exploratory Data Analysis
- [x] Statistical summaries
- [x] Distribution analysis
- [x] Correlation analysis

### ✅ Data Preprocessing
- [x] Encode categorical variables
- [x] Normalize numerical features
- [x] Feature engineering

### ✅ Clustering Model
- [x] Implement K-Means algorithm
- [x] Elbow Method analysis
- [x] Silhouette Score calculation
- [x] Davies-Bouldin Index evaluation

### ✅ Visualizations
- [x] Elbow curve
- [x] Silhouette scores plot
- [x] Davies-Bouldin scores
- [x] Cluster distribution charts
- [x] PCA 2D visualization
- [x] Demographic analysis plots
- [x] Spending patterns visualization
- [x] Revenue contribution analysis

### ✅ Business Insights
- [x] Segment characteristics analysis
- [x] Customer profiles
- [x] Segment naming
- [x] Marketing recommendations
- [x] Business insights report

## 📈 Expected Customer Segments

The K-Means algorithm typically identifies segments such as:

1. **High-Value Customers** - Premium customers with high spending and income
2. **Loyal Customers** - Regular purchasers with consistent buying patterns
3. **Frequent Buyers** - High purchase frequency with moderate spending
4. **Occasional Buyers** - Low frequency but significant transaction values
5. **Price-Sensitive Customers** - Budget-conscious buyers
6. **At-Risk Customers** - Low engagement and spending (need retention focus)
7. **Emerging Customers** - New customers with growth potential
8. **Premium Customers** - Elite segment with highest lifetime value

## 🧮 Statistical Methods Used

### 1. **Elbow Method**
- Identifies optimal K by finding the "elbow" in the inertia curve
- Measures within-cluster sum of squares (WCSS)

### 2. **Silhouette Score**
- Measures how similar objects are within their cluster vs. other clusters
- Range: -1 to 1 (higher is better)
- Optimal K typically has highest silhouette score

### 3. **Davies-Bouldin Index**
- Measures cluster separation
- Range: 0 to ∞ (lower is better)
- Indicates how distinct clusters are from each other

### 4. **Principal Component Analysis (PCA)**
- Reduces dimensionality for visualization
- Preserves maximum variance in 2D representation

## 💡 Business Recommendations Strategy

### For High-Value Customers:
- VIP retention programs
- Exclusive benefits and early access
- Personalized service
- Premium membership tiers

### For At-Risk Customers:
- Win-back campaigns
- Special promotional offers
- Re-engagement surveys
- Referral bonuses

### For Growth-Potential Customers:
- Cross-sell/upsell campaigns
- Educational content
- Seasonal promotions
- Personalized recommendations

## 📊 Output Files

### Data Files
- `customer_data.csv` - Original raw data
- `customer_data_processed.csv` - Cleaned and processed data
- `customer_data_scaled.csv` - Normalized features
- `customer_data_clustered.csv` - Data with cluster assignments

### Visualizations (PNG files in `outputs/`)
1. Elbow method curve
2. Silhouette score analysis
3. Davies-Bouldin index comparison
4. Cluster distribution (bar + pie charts)
5. PCA 2D cluster visualization
6. Demographic analysis by cluster
7. Spending patterns analysis
8. Revenue contribution by segment
9. Conversion opportunities and revenue uplift analysis

## 🌐 Local Site Viewer
Open the generated static dashboard in your browser:

```bash
start site/index.html
```

This will display the report, visualizations, data links, and inline business insights in a local browser page.

### Reports
- `business_insights.txt` - Comprehensive business analysis

## 🔧 Configuration & Customization

### Adjust K-Means Parameters

Edit `src/clustering_model.py`:
```python
KMeansSegmentation(
    df_scaled,
    n_init=10,           # Number of times algorithm runs
    random_state=42      # Reproducibility seed
)
```

### Modify Data Generation

Edit `src/data_generator.py`:
```python
create_sample_dataset(
    output_path='data/customer_data.csv',
    n_customers=1000     # Number of customers to generate
)
```

### Customize Visualizations

All visualization parameters can be modified in `src/visualization.py`:
- Figure sizes
- Color schemes
- DPI resolution
- Plot styles

## 🎓 Learning Outcomes

After completing this project, you will understand:

1. **K-Means Clustering** - Unsupervised machine learning algorithm
2. **Feature Scaling** - Importance of normalization
3. **Optimal K Selection** - Statistical methods for cluster determination
4. **Customer Segmentation** - Business application of ML
5. **Data Visualization** - Creating insights from data
6. **Business Intelligence** - Converting analytics to actionable recommendations

## 📚 Technologies & Libraries

- **Python 3.8+** - Programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning algorithms
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical data visualization
- **Jupyter** - Interactive notebooks

## 🐛 Troubleshooting

### Issue: Missing values in output
**Solution:** Check `data_preprocessing.py` for imputation strategy

### Issue: K-Means not converging
**Solution:** Increase `n_init` parameter or adjust `random_state`

### Issue: Visualizations not saving
**Solution:** Ensure `outputs/` directory exists

### Issue: Out of memory with large datasets
**Solution:** Reduce number of customers or use data sampling

## 📝 Next Steps & Enhancements

1. **Power BI Dashboard** - Create interactive dashboards
2. **RFM Analysis** - Integrate Recency, Frequency, Monetary analysis
3. **Predictive Modeling** - Build classification models to predict new customer segments
4. **A/B Testing** - Test marketing recommendations effectiveness
5. **Real-time Updates** - Stream processing for live customer data
6. **API Development** - RESTful API for segment predictions

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional clustering algorithms (DBSCAN, Hierarchical)
- Advanced visualizations
- Performance optimization
- Documentation expansion

## 📄 License

This project is provided for educational purposes.

## 📞 Support

For questions or issues, refer to the code documentation and comments throughout the project files.

## ✨ Summary

This customer segmentation system provides a complete, production-ready pipeline for identifying customer segments and generating actionable business insights. The modular structure allows for easy customization and integration into existing data infrastructure.

**Happy Analyzing! 🎯📊**
