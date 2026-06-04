# Setup and Execution Guide

## Quick Start

### 1. Environment Setup

```bash
# Navigate to project directory
cd "d:\Customer Segmentation"

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Pipeline

```bash
cd src
python main.py
```

## Detailed Component Usage

### Generate Custom Dataset

```bash
python -c "from data_generator import create_sample_dataset; create_sample_dataset(n_customers=2000)"
```

### Launch Jupyter Notebook

```bash
jupyter notebook notebooks/customer_segmentation_analysis.ipynb
```

## Expected Output

### Console Output:
- Data generation progress
- Preprocessing statistics
- Clustering metrics
- Segment analysis
- Business insights

### Generated Files:
- `data/*.csv` - Various data stages
- `outputs/*.png` - 8 visualization files
- `reports/*.txt` - Business insights report

## Performance Tips

- **For datasets > 100K customers:** Increase processing time and memory
- **For faster execution:** Reduce cluster range (2-8 instead of 2-10)
- **For better results:** Increase n_init parameter (default: 10)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | Ensure venv is activated and pip install completed |
| Memory error | Reduce number of customers or use lower precision |
| Plots not showing | Check outputs directory is created |

## File Dependencies

```
main.py
├── data_generator.py
├── data_preprocessing.py
├── clustering_model.py
├── visualization.py
└── business_insights.py
```

All modules are called in sequence by main.py.
