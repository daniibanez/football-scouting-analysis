# Football Scouting Project

## Overview

This project aims to identify undervalued young forwards using a data-driven approach.

The model evaluates players based on:

* Performance
* Growth potential
* Market value
* Tactical fit

The goal is to simulate a real-world scouting process and support recruitment decisions.

---

## Methodology

The analysis follows these steps:

1. **Data Cleaning**

   * Selection of relevant attributes
   * Removal of duplicates

2. **Filtering**

   * Focus on forwards (ST position)
   * Young players (≤ 25 years)
   * Minimum performance threshold

3. **Feature Engineering**

   * Performance score (based on pace, shooting, dribbling, physical)
   * Growth = potential - overall
   * Value score (performance adjusted by market value)

4. **Scoring Model**

   * Combined metric using weighted sum of:

     * Performance
     * Growth
     * Value

5. **Tactical Fit**

   * Players are compared to a predefined profile using Euclidean distance
   * Lower distance = better fit

6. **Final Ranking**

   * Players are ranked based on overall score and tactical fit

---

## Key Insights

* Players combining high performance and low market value represent the best opportunities
* Younger players with high growth potential offer better long-term value
* Tactical fit helps distinguish between good players and suitable players
* The model identifies realistic transfer targets such as:

  * Adeyemi
  * Osimhen
  * Isak

---

## Limitations

* Based on FIFA data, not real match performance
* Uses a sample of the dataset for efficiency
* Manual weighting system (not optimized)
* Does not include contextual factors (team tactics, injuries, leagues)

---

## Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib

---

## Project Structure

```
football-scouting/
│
├── data/
├── notebooks/
│   └── scouting.ipynb
├── src/
│   └── scouting.py
├── README.md
├── requirements.txt
```

---

## How to Run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Run the notebook:

```
notebooks/scouting.ipynb
```

---

## Data

Dataset based on EA Sports FIFA player data.

(Note: Full dataset is not included due to size constraints)
