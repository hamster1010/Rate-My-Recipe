# Rate My Recipe

## Project Overview

Rate My Recipe is an individual Python project developed for
the Coding for Data Science and Data Management course at
the University of Milan, Academic Year 2026/2027.

The project analyzes Food.com recipes and user ratings to
develop a ranking method that considers both average ratings
and the number of ratings using Bayesian averaging.

## Research Objectives

- Load, inspect and clean recipe and user rating data.
- Identify recipes with short preparation times.
- Compare naive average-rating rankings with Bayesian rankings.
- Investigate the effect of different Bayesian prior weights.
- Visualize and export the highest-ranked recipes.

## Data Source

The project uses the Food.com Recipes and Interactions dataset
available on Kaggle:

[Food.com Recipes and Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions)

Download the following two files:

- `RAW_recipes.csv`
- `RAW_interactions.csv`

Place both files inside the `data/` directory.

The original datasets are excluded from Git version control
because of their size.

## Project Structure

```text
Rate-My-Recipe/
├── data/
│   └── .gitkeep
├── notebooks/
│   ├── bayesian_demo.ipynb
│   ├── reciperank_walkthrough.ipynb
│   └── top_quick_recipes.csv
├── reciperank/
│   ├── __init__.py
│   ├── analysis.py
│   ├── collection.py
│   ├── models.py
│   └── plots.py
├── .gitignore
├── requirements.txt
└── README.md
```

### Python Modules

| Module | Responsibility |
|---|---|
| models.py | Recipe class and data representation |
| collection.py | Data loading and cleaning |
| analysis.py | Data aggregation, merging, filtering and Bayesian scoring |
| plots.py | Ranking and comparison visualizations |

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/hamster1010/Rate-My-Recipe.git
cd Rate-My-Recipe
```

Install the required dependencies in a compatible Python environment:

```bash
python -m pip install -r requirements.txt
```

Download the required CSV files and place them inside `data/`.

### Dependencies

- pandas 3.0.3
- numpy 2.4.6
- matplotlib 3.11.0
- jupyterlab 4.5.9
- notebook 7.5.7

## How to Run

From the project root, launch Jupyter Notebook:

```bash
jupyter notebook
```

Alternatively, launch JupyterLab:

```bash
jupyter lab
```

Open the notebooks in the `notebooks/` directory:

1. `bayesian_demo.ipynb`: a small synthetic example demonstrating
   the Bayesian averaging method.
2. `reciperank_walkthrough.ipynb`: the complete data analysis,
   ranking, sensitivity analysis and visualization.

Restart the kernel and run all cells from top to bottom.

## Methodology

### Data Cleaning

The data preparation process includes:

- Removing recipes with missing essential fields.
- Treating zero ratings as missing explicit ratings.
- Retaining valid ratings from 1 to 5.
- Keeping missing review text because it is not required
  for numerical ranking.
- Excluding zero-minute recipes from the quick-recipe analysis.
- Aggregating average ratings and rating counts by recipe ID.

### Bayesian Ranking

The Bayesian weighted rating is calculated as:

$$
S = \frac{vR + mC}{v + m}
$$

Where:

- S: adjusted quality score.
- R: average valid rating of a recipe.
- v: number of valid ratings.
- m: prior weight controlling shrinkage.
- C: unweighted mean of recipe-level average ratings
  in the quick-recipe dataset.

The baseline analysis uses m = 10.

Bayesian averaging reduces ranking instability by shrinking
ratings based on small samples toward a reference mean.

### Sensitivity Analysis

The project compares six prior weights:

0, 5, 10, 25, 50 and 100.

The dataset and reference mean remain fixed to isolate
the effect of the prior weight.

## Main Results

| Metric | Result |
|---|---:|
| Original recipes | 231,637 |
| Recipes after initial cleaning | 231,636 |
| Original rating records | 1,132,367 |
| Valid rating records | 1,071,520 |
| Recipes between 1 and 30 minutes | 96,190 |
| Recipes between 1 and 15 minutes | 42,068 |

### Ranking Comparison

| Ranking Method | Average Rating Count of Top 10 Recipes |
|---|---:|
| Naive average-rating ranking | 2.3 |
| Bayesian ranking (m = 10) | 96.9 |

### Prior Weight Sensitivity

| Prior Weight | Highest Score | Mean Rating Count of Top 10 |
|---:|---:|---:|
| 0 | 5.000 | 2.3 |
| 5 | 4.974 | 67.0 |
| 10 | 4.952 | 96.9 |
| 25 | 4.914 | 116.8 |
| 50 | 4.883 | 209.9 |
| 100 | 4.837 | 410.9 |

The results show that stronger shrinkage generally favors
recipes supported by more ratings among the top-ranked recipes.

The prior weight of 10 is retained as a reasonable baseline,
rather than a statistically optimized parameter.

## Visualizations and Output

The project produces:

- Bayesian ranking charts.
- Rating count comparisons between ranking methods.
- Sensitivity analysis tables.
- An exported CSV file containing the top 50 quick recipes.

The exported results are available in:

[Top Quick Recipes](notebooks/top_quick_recipes.csv)

## Limitations

- Zero ratings are treated as missing explicit ratings.
- Zero-minute preparation records are excluded.
- User ratings may reflect subjective preferences.
- The ranking does not directly evaluate nutritional quality.
- The prior weight is not statistically optimized.

## Conclusion

Bayesian averaging provides a more balanced recipe ranking
by considering both average ratings and the number of ratings.

The analysis demonstrates how Bayesian shrinkage can reduce
the influence of small review samples without automatically
excluding recipes with few ratings.

## Course Information

- University: University of Milan
- Course: Coding for Data Science and Data Management
- Module: Python
- Academic Year: 2026/2027
- Project Type: Individual Project
