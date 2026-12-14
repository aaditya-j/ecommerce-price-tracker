# RetailTracker: E-Commerce Price & Inventory Dashboard

RetailTracker is an interactive, data-driven web application built with Python and Streamlit to monitor product pricing variations, evaluate catalog wholesale costs, and automate inventory alert tracking. This project bridges software development with business operational logic to solve everyday retail distribution challenges.

## 📊 Core Operational Features
* **Real-Time Profit Margin Calculations:** Automatically computes the gross profit margins for inventory catalog products on the fly using automated data formulas.
* **Smart Supply-Chain Status Triggers:** Implements programmatic logic to track current warehouse stock counts and instantly issue warnings for low stock or critical out-of-stock items.
* **Alphanumeric Search Indexing:** Includes localized text queries and dynamic category selection filters allowing management to isolate specific products instantly.
* **Executive Data Visualizations:** Renders built-in visual analytics charts tracking the relationships between itemized wholesale costs, retail pricing matrixes, and total catalog assets.

## 🛠️ Technology Stack
* **Language:** Python 3
* **Data Core:** Pandas DataFrames
* **Web Architecture:** Streamlit Framework
* **Development Platform:** Google Colab Cloud Virtual Machine

## 📂 Project Directory Structure
```text
├── app.py          # Core Streamlit application frontend and business logic pipeline
└── README.md       # Professional repository documentation and configuration guide
```

## 🚀 Local Installation & Setup Instructions
To run this application dashboard on your local machine, follow these three simple steps:

1. **Clone this repository to your local system:**
   ```bash
   git clone https://github.com
   cd RetailTracker
   ```

2. **Install the required python dependencies:**
   ```bash
   pip install streamlit pandas
   ```

3. **Launch the interactive Streamlit server dashboard:**
   ```bash
   streamlit run app.py
   ```
