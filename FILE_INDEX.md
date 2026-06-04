# Project File Index & Navigation Guide

## 📑 Complete File Structure

```
Customer Segmentation/ [ROOT]
│
├── 📖 DOCUMENTATION & GUIDES
│   ├── README.md                      ⭐ START HERE - Main documentation
│   ├── QUICK_START.md                 ⚡ Fast execution guide (2 min read)
│   ├── SETUP.md                       🔧 Installation & setup instructions
│   ├── PROJECT_REFERENCE.md           📚 Complete reference guide
│   ├── DATA_DICTIONARY.md             📊 Data field descriptions
│   ├── FILE_INDEX.md                  📄 This file
│   └── config.ini                     ⚙️  Configuration settings
│
├── 🐍 SOURCE CODE (src/)
│   ├── main.py                        🚀 RUN THIS! Main pipeline orchestrator
│   ├── data_generator.py              📝 Generates synthetic customer data
│   ├── data_preprocessing.py          🧹 Data cleaning & preprocessing
│   ├── clustering_model.py            🎯 K-Means clustering algorithm
│   ├── visualization.py               📊 Creates all visualizations
│   └── business_insights.py           💡 Generates insights & recommendations
│
├── 📓 JUPYTER NOTEBOOKS (notebooks/)
│   └── customer_segmentation_analysis.ipynb  🎓 Interactive analysis notebook
│
├── 📂 DATA FOLDERS (Auto-created when running)
│   ├── data/                          💾 Data files storage
│   │   ├── customer_data.csv          ← Original raw data
│   │   ├── customer_data_processed.csv ← After preprocessing
│   │   ├── customer_data_scaled.csv   ← Normalized features
│   │   └── customer_data_clustered.csv ← Final with clusters
│   │
│   ├── outputs/                       📊 Visualization files
│   │   ├── 01_elbow_method.png
│   │   ├── 02_silhouette_scores.png
│   │   ├── 03_davies_bouldin_scores.png
│   │   ├── 04_cluster_distribution.png
│   │   ├── 05_pca_clusters.png
│   │   ├── 06_demographic_analysis.png
│   │   ├── 07_spending_patterns.png
│   │   └── 08_revenue_contribution.png
│   │
│   └── reports/                       📄 Generated reports
│       ├── business_insights.txt      ← Main insights report
│       └── cluster_summary.csv        ← (If running Jupyter)
│
├── 📊 POWER BI (dashboards/)
│   └── POWER_BI_GUIDE.md             📈 Dashboard creation guide
│
├── 🔧 PROJECT FILES
│   ├── requirements.txt               📦 Python dependencies list
│   └── .gitignore                     🚫 Git ignore patterns
│
└── 📋 REFERENCE
    ├── This file structure
    ├── All necessary documentation
    └── Complete project setup
```

---

## 🗂️ Navigation Guide by Use Case

### 👤 I'm New to This Project
**Read in this order:**
1. `QUICK_START.md` - Get running in 2 minutes
2. `README.md` - Understand the full project
3. Run: `python src/main.py`
4. Check outputs in `outputs/` folder

### 💻 I Want to Run It Immediately
1. `pip install -r requirements.txt`
2. `python src/main.py`
3. Done! Check `outputs/` folder

### 📚 I Want to Understand Everything
1. `README.md` - Overview
2. `PROJECT_REFERENCE.md` - Complete reference
3. `DATA_DICTIONARY.md` - Data descriptions
4. Read `src/main.py` code comments
5. Open `notebooks/customer_segmentation_analysis.ipynb`

### 🔧 I Want to Customize It
1. Edit `config.ini` for settings
2. Modify `src/*.py` files for logic
3. Run `python src/main.py` again
4. Check results in `outputs/`

### 📊 I Want to Create a Dashboard
1. Read `dashboards/POWER_BI_GUIDE.md`
2. Load `data/customer_data_clustered.csv` into Power BI
3. Follow step-by-step instructions
4. Create visualizations

### 📈 I Want to Use My Own Data
1. Prepare CSV file with same columns
2. Replace `data/customer_data.csv`
3. Run `python src/main.py`
4. Pipeline will process your data

### 🎓 I Want to Learn Machine Learning
1. Read `README.md` - Theory section
2. Read `PROJECT_REFERENCE.md` - Methods explained
3. Open `notebooks/` and run cells interactively
4. Modify code and experiment

---

## 📖 File Purpose Reference

### Quick Lookup Table

| File | Purpose | Read If You Want To... |
|------|---------|------------------------|
| **README.md** | Full project documentation | Understand everything |
| **QUICK_START.md** | 2-minute execution guide | Get running fast |
| **SETUP.md** | Installation & setup | Install dependencies |
| **PROJECT_REFERENCE.md** | Complete reference | Deep understanding |
| **DATA_DICTIONARY.md** | Data field descriptions | Know your data |
| **config.ini** | Configuration parameters | Customize settings |
| **main.py** | Pipeline orchestrator | Run everything |
| **data_generator.py** | Generates sample data | Create test data |
| **data_preprocessing.py** | Data cleaning | Understand data prep |
| **clustering_model.py** | K-Means algorithm | Learn clustering |
| **visualization.py** | Chart creation | Create charts |
| **business_insights.py** | Insights generation | Get recommendations |
| **Jupyter notebook** | Interactive analysis | Experiment & learn |
| **POWER_BI_GUIDE.md** | Dashboard creation | Build BI dashboard |

---

## 🎯 Execution Paths

### Path 1: Minimal (5 minutes)
```
1. pip install -r requirements.txt
2. python src/main.py
3. Open outputs/ folder
4. View charts
```

### Path 2: Standard (20 minutes)
```
1. Read QUICK_START.md
2. pip install -r requirements.txt
3. python src/main.py
4. Review outputs/ folder
5. Read reports/business_insights.txt
6. Check data/customer_data_clustered.csv
```

### Path 3: Complete (1-2 hours)
```
1. Read README.md
2. Read PROJECT_REFERENCE.md
3. Read DATA_DICTIONARY.md
4. pip install -r requirements.txt
5. python src/main.py
6. Review all outputs
7. Open Jupyter notebook
8. Read & run cells
9. Start Power BI setup
```

### Path 4: Expert (Customization)
```
1. Review config.ini
2. Examine source code
3. Modify parameters
4. Use your own data
5. Create custom scripts
6. Build Power BI dashboard
7. Deploy to production
```

---

## 🚀 Quick Command Reference

```bash
# Navigate to project
cd "d:\Customer Segmentation"

# Install dependencies
pip install -r requirements.txt

# Run complete pipeline
python src/main.py

# Run Jupyter notebook
jupyter notebook notebooks/customer_segmentation_analysis.ipynb

# View file contents
type README.md

# List folder contents
dir
```

---

## 📊 Data Flow

```
Raw Data (customer_data.csv)
    ↓
Data Preprocessing (data_preprocessing.py)
    ↓
Cleaned Data (customer_data_processed.csv)
    ↓
Feature Scaling (clustering_model.py)
    ↓
Scaled Data (customer_data_scaled.csv)
    ↓
K-Means Clustering (clustering_model.py)
    ↓
Clustered Data (customer_data_clustered.csv)
    ↓
Visualizations (visualization.py)
    ↓
Charts (outputs/*.png)
    ↓
Analysis (business_insights.py)
    ↓
Report (reports/business_insights.txt)
```

---

## ✅ Project Completion Checklist

**Documentation:**
- ✅ README.md - Complete
- ✅ QUICK_START.md - Complete
- ✅ SETUP.md - Complete
- ✅ PROJECT_REFERENCE.md - Complete
- ✅ DATA_DICTIONARY.md - Complete

**Source Code:**
- ✅ main.py - Main pipeline
- ✅ data_generator.py - Data generation
- ✅ data_preprocessing.py - Preprocessing
- ✅ clustering_model.py - Clustering
- ✅ visualization.py - Visualizations
- ✅ business_insights.py - Insights

**Notebooks:**
- ✅ customer_segmentation_analysis.ipynb - Jupyter notebook

**Guides:**
- ✅ POWER_BI_GUIDE.md - Dashboard guide

**Configuration:**
- ✅ config.ini - Settings
- ✅ requirements.txt - Dependencies
- ✅ .gitignore - Git configuration

**Folders:**
- ✅ data/ - (Auto-created)
- ✅ outputs/ - (Auto-created)
- ✅ reports/ - (Auto-created)

---

## 🎯 Next Steps After Running

1. **View Results**
   - Check `outputs/` for visualizations
   - Review `reports/business_insights.txt`

2. **Understand Clusters**
   - Review each chart
   - Read segment descriptions

3. **Create Power BI Dashboard**
   - Follow `dashboards/POWER_BI_GUIDE.md`
   - Load CSV data

4. **Take Action**
   - Implement marketing strategies
   - Monitor KPIs
   - Track results

---

## 📞 When You Need Help

| Question | Check This File |
|----------|-----------------|
| How do I run it? | QUICK_START.md |
| How do I install? | SETUP.md |
| What's in my data? | DATA_DICTIONARY.md |
| What does each file do? | FILE_INDEX.md (this file) |
| Full explanation needed? | PROJECT_REFERENCE.md |
| How do I make a dashboard? | dashboards/POWER_BI_GUIDE.md |
| Code explanation? | Read comments in src/ files |
| Interactive learning? | Open Jupyter notebook |

---

## 🎓 Learning Progression

```
Level 1: User
├─ Read QUICK_START.md
├─ Run pipeline
└─ View results

Level 2: Analyst
├─ Read README.md & PROJECT_REFERENCE.md
├─ Understand data in DATA_DICTIONARY.md
├─ Create Power BI dashboard
└─ Generate insights

Level 3: Developer
├─ Study source code
├─ Run Jupyter notebook
├─ Modify parameters
└─ Customize pipeline

Level 4: Expert
├─ Deep code review
├─ Implement enhancements
├─ Deploy to production
└─ Monitor & maintain
```

---

**Last Updated:** June 4, 2026  
**Status:** ✅ Complete & Ready  
**Difficulty:** Beginner-Friendly  

---

*Start with QUICK_START.md for fastest results! 🚀*
