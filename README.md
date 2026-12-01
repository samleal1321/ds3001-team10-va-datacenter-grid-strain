# DS 3001 Semester Project

Fork this repository once for your team and use the fork as the single record of your semester project.

## Project information

- **Project title:** Data Centers and Grid Strain: A Virginia Model Applied to Texas and Georgia
- **Team members:**  Fabrizzio Espinoza Andia, Sam Leal, Araceli Soto Constancio, Kevin Teng
- **Repository URL:** https://github.com/samleal1321/ds3001-team10-va-datacenter-grid-strain
- Migrated to the current repository from https://github.com/KevinT135/DS3001-Final-Project to conform to required template

## Repository structure

```text
.
├── README.md
├── notebook.ipynb
├── final_report.docx
└── data/
    └── README.md
```

- `notebook.ipynb` is the primary notebook. It runs from beginning to end
  and reproduce the results reported in `final_report.docx`.
- `final_report.docx` is the required report template. Complete it without
  changing the filename.
- `data/` contains the data needed to reproduce the analysis or instructions
  for obtaining data that cannot be included in the repository.

## Getting started

1. Fork this repository and clone your team's fork.
2. Replace the project-information placeholders above and in `notebook.ipynb`.
3. Add your data or complete access instructions in `data/README.md`.
4. Develop the complete analysis in `notebook.ipynb` using regular,
   descriptive Git commits.
5. Complete `final_report.docx` from the included template and keep it in the
   repository.

## Before submission

- Restart the notebook kernel and run every cell from beginning to end.
- Confirm that the report links to the repository, `notebook.ipynb`, and the
  data or stable data-access instructions.
- Confirm that all required project files are committed and pushed.

## Question

Is Virginia's data center boom driving a measurable strain on its electricity grid, and can Virginia's pattern be used to estimate data center electricity use in Texas and Georgia?

## Summary of results

- In 2025, Virginia's commercial electricity sales were **30.1 TWh above the 2010–2019 pattern** (Ridge regression), about **3,430 MW of extra demand every hour of the year**. Residential sales stayed flat over the same period.
- Dividing that gap by Virginia's data center square footage gives about **74 watts per sqft**. Applied to Texas and Georgia, that estimates about **1,700 MW** and **590 MW** of data center load. In Georgia, 5 of 8 data center counties need more power than their local plants supply.
- Four models were compared on the same setup (Ridge/Lasso, decision tree, random forest, kNN). The decision tree, random forest and kNN can't predict above their highest training month, so only the linear model gives a fair estimate of the pre-boom pattern.

## Repository structure

```text
.
├── README.md
├── notebook.ipynb            # primary notebook: runs start to finish and reproduces all results
├── final_report.docx         # final report
├── data/
│   ├── README.md             # sources, download dates, and how to recreate the data
│   ├── raw/                  # original downloads (IM3, EIA-860, EIA-861M, Census counties)
│   └── cleaned/              # cleaned files created by notebook.ipynb
├── outputs/                  # charts and result tables created by notebook.ipynb
└── individual_models/        # each team member's original model, for reference
```

- `notebook.ipynb` is the primary notebook. It runs from beginning to end and reproduces the results reported in `final_report.docx`.
- `final_report.docx` is the required report template.
- `data/` contains all data needed to reproduce the analysis. See `data/README.md` for sources.
- `individual_models/` holds each member's original model. These were written before the team's shared setup, so the final versions are in `notebook.ipynb`.

## How to run

1. Clone the repository.
2. Install the packages: `pip install pandas numpy matplotlib scikit-learn openpyxl`
3. Open `notebook.ipynb` from the repository's main folder and run all cells (about 1 minute).
   The notebook rebuilds `data/cleaned/` from `data/raw/` and saves charts and tables to `outputs/`.
