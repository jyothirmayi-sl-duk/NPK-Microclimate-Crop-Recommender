# crop-suitability-recommender
# NPK and Microclimate Crop Recommendation System

## Project Overview

The NPK and Microclimate Crop Recommendation System is a Python-based project that analyses soil nutrients and environmental conditions to study crop suitability.

The system uses nitrogen (N), phosphorus (P), potassium (K), temperature, humidity, pH, and rainfall data to perform data analysis and generate visualizations.

## Objectives

- Process and validate the crop recommendation dataset.
- Analyse soil nutrient and climate characteristics.
- Compare crop requirements using statistical methods.
- Identify patterns in rainfall, pH, and nutrient levels.
- Generate visual reports and interactive dashboards.

## Dataset Description

The project uses a crop recommendation dataset containing:

- 2,200 records
- 22 crop categories
- 7 numerical features: N, P, K, temperature, humidity, pH, and rainfall
- 1 target column: crop label

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Plotly

## Project Structure

```text
NPK-Microclimate-Crop-Recommender/
├── data/
│   ├── raw/
│   └── processed/
├── reports/
│   ├── figures/
│   └── visualizations/
├── src/
│   ├── ingestion.py
│   ├── analyzer.py
│   ├── visualizer.py
│   └── run_pipeline.py
├── run_pipeline.py
└── README.md
```

## Pipeline Workflow

1. **Data Ingestion:** Reads the raw dataset, validates records, and generates cleaned data and an audit log.
2. **Data Analysis:** Performs statistical analysis, crop-wise comparisons, nutrient analysis, and environmental pattern analysis.
3. **Data Visualization:** Generates plots and interactive dashboards to present the analysis results.
4. **Pipeline Execution:** The main script coordinates the modules and executes the complete workflow.

## Installation

Install the required Python libraries:

```bash
pip install numpy pandas matplotlib seaborn plotly
```

## Running the Project

From the project root directory, execute:

```bash
python run_pipeline.py
```

## Generated Outputs

The pipeline generates:

- Cleaned dataset in `data/processed/`
- Data validation audit log in `data/processed/`
- Analysis figures in `reports/figures/`
- Interactive dashboards in the reports directories

## Execution Status

The pipeline was successfully executed on the dataset containing 2,200 records. All 2,200 records passed the current validation checks, with no rejected records.

## Conclusion

This project combines data ingestion, statistical analysis, and visualization to explore relationships between soil nutrients, environmental conditions, and crop categories. The modular pipeline makes the analysis organized and repeatable.