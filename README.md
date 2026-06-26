# Anomaly Detection Research

Research notebooks and Python implementations for comparing standard Isolation Forest with a K-Means-based Isolation Forest variant.

The project contains reusable model code, experiment notebooks, generated figures and tables, a network security dataset, and PDF documentation.

## Repository Structure

- `src/anomaly_detection/` - Python package with Isolation Forest implementations.
- `notebooks/` - numbered experiment notebooks in recommended reading/execution order.
- `notebooks/archive/` - legacy exploratory notebook retained for reference.
- `data/raw/` - input datasets used by the notebooks.
- `reports/figures/` - generated plots grouped by experiment area.
- `reports/tables/` - generated CSV summaries grouped by experiment area.
- `docs/` - project report and presentation PDFs.
- `tests/` - smoke tests for imports and model behavior.

## Notebooks

- `01_algorithm_visualizations.ipynb` - visual demonstrations of model behavior on synthetic datasets.
- `02_runtime_and_accuracy_benchmarks.ipynb` - runtime, scaling, and accuracy comparisons.
- `03_parameter_sensitivity_analysis.ipynb` - contamination, ensemble size, and subsampling studies.
- `04_network_security_case_study.ipynb` - anomaly detection case study on the embedded system network security dataset.
- `05_extended_isolation_forest_experiments.ipynb` - additional benchmark experiments involving external libraries.

## Installation

Create a virtual environment and install the project in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

For notebook usage:

```bash
python -m pip install -e ".[notebooks]"
```

For optional benchmark notebooks that use external anomaly detection libraries:

```bash
python -m pip install -e ".[notebooks,benchmarks]"
```

## Verification

Install the development dependencies and run the smoke tests with:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

The tests check that the package imports correctly and that both Isolation Forest implementations can fit, score, and predict on a small dataset.
