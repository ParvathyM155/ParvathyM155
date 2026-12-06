<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" alt="Parvathy M, Aspiring Data Analyst" width="100%">
</picture>

**Data analyst in training, focused on fraud analytics, forecasting and NLP.**

I'm a BCA (Hons.) student in Artificial Intelligence and Data Science. I build end-to-end analytics projects, from messy source data through SQL and Python analysis to models and dashboards, and I check every result against a baseline before I trust it.

<a href="mailto:parvathym133@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email" height="44"></picture></a>
<a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn" height="44"></picture></a>
<a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repos-dark.svg"><img src="assets/btn-repos-light.svg" alt="Repositories" height="44"></picture></a>

## Highlights

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kpi-dark.svg">
  <img src="assets/kpi-light.svg" alt="200K transactions screened for fraud, 12 fraud patterns found with SQL alone, 73K retail transactions analysed, 98.4% phishing detection accuracy" width="100%">
</picture>

| | |
|---|---|
| **Target role** | Data Analyst (internship or entry-level) |
| **Focus areas** | Fraud and anomaly detection, applied NLP, forecasting, data storytelling |
| **Education** | BCA (Hons.), Artificial Intelligence and Data Science, Chinmaya Vishwa Vidyapeeth, Ernakulam (expected 2028) |
| **Core stack** | SQL (MySQL), Python (Pandas, NumPy, scikit-learn), Streamlit, Plotly, Power BI, Excel |
| **Experience** | 4 internships, plus ISRO-IIRS geodata analytics and IBM programs |
| **Location** | Thrissur, Kerala, India |

## Featured projects

### RedFlag: fraud detection engine in pure SQL
`MySQL` `window functions` `correlated subqueries`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/c-net-dark.svg">
  <img src="assets/c-net-light.svg" alt="A transaction network where a burst of rapid transactions is flagged as velocity fraud and a chain of linked accounts is flagged as a money-mule chain" width="100%">
</picture>

- **Problem:** detect fraud in a large transaction set using SQL alone, with no Python and no ML libraries.
- **Approach:** rule-based detection over 200,000 simulated fintech transactions, using `GROUP BY / HAVING`, correlated subqueries, and window functions (`LAG`, `ROW_NUMBER`).
- **Result:** surfaced **12 distinct fraud patterns**, including velocity fraud, card testing, money-mule chains, and merchant collusion.

[View the code](https://github.com/ParvathyM155/redflag-sql)

### Retail sales analytics and forecasting
`Python` `Pandas` `Statsmodels` `scikit-learn` `Streamlit` `Plotly`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/c-bars-dark.svg">
  <img src="assets/c-bars-light.svg" alt="Category mix and unit price strongly drive revenue, while discount depth and promotions show no measurable effect on units sold" width="100%">
</picture>

- **Problem:** find out what actually drives revenue across 8 stores, and forecast the next six months.
- **Approach:** cleaned 73,000 transactions over two years (mixed date formats, net revenue validated against the discount formula), ran a regression-based driver analysis, forecast with Holt-Winters against a seasonal-naive baseline, and segmented stores into 3 behavioural groups with KMeans and PCA.
- **Result:** promotions and discount depth had **no measurable effect on units sold**, while category mix and unit price drove revenue far more. Delivered as an interactive Streamlit dashboard with region, category, and date filters and KPI cards.

[View the code](https://github.com/ParvathyM155/retail-sales-forecasting)

### Phishing email detection with NLP
`Python` `scikit-learn` `TF-IDF`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/c-gauge-dark.svg">
  <img src="assets/c-gauge-light.svg" alt="Text and metadata features feed a Random Forest classifier, and the gauge swings to 96 percent phishing for an unseen email" width="100%">
</picture>

- **Problem:** classify emails as phishing or legitimate.
- **Approach:** combined TF-IDF text features with URL-count and message-length metadata across 82,486 emails, then trained and compared Logistic Regression, Random Forest, Naive Bayes, and a Neural Network on accuracy, precision, recall, and F1.
- **Result:** the Random Forest reached **98.41% accuracy**, and a live prediction demo returned 96% confidence on an unseen phishing email.

[View the code](https://github.com/ParvathyM155/phishing-email-detection)

### AI GitHub Project Reviewer
`Python` `TextBlob` `GitHub API` `Streamlit` `Plotly`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/c-radar-dark.svg">
  <img src="assets/c-radar-light.svg" alt="A README is scanned and scored on professionalism, hiring appeal and ATS keyword strength, shown as a radar chart of sample output" width="100%">
</picture>

- **Problem:** give developers recruiter-style feedback on how a project README reads.
- **Approach:** pulled READMEs through the GitHub API and scored them with rule-based NLP (TextBlob) on professionalism, hiring appeal, and ATS keyword strength.
- **Result:** a deployed Streamlit app with Plotly visualisations. The radar above shows sample output.

[View the code](https://github.com/ParvathyM155/AI-Github-Project-Reviewer)

<details>
<summary><b>More projects</b></summary>

- [Netflix Data Exploration](https://github.com/ParvathyM155/Netflix_Data_Exploration): EDA on ~8,800 titles, a TF-IDF recommendation engine, and a live Streamlit dashboard
- [Fake News Detection](https://github.com/ParvathyM155/fake-news-detection): a text-classification pipeline with TF-IDF, embeddings, KNN, and Logistic Regression implemented from scratch in NumPy
- [Salary Prediction](https://github.com/ParvathyM155/Salary_Prediction_Using_Machine_Learning): a Gradient Boosting classifier on census data (~87% accuracy, 0.92 ROC-AUC)
- [SpendDNA](https://github.com/ParvathyM155/SpendDNA--Transaction_Analysis): UPI and bank transaction analysis with anomaly detection, built with pandas and NumPy only
- [Airbnb NYC Listings EDA](https://github.com/ParvathyM155/Event_Data_Analysis_Project): data cleaning and eight charts, published as a project website
- [Bangalore Tech Salary Decoder](https://github.com/ParvathyM155/Salary_Decoder): skill premiums and pay-gap analysis across 1,000 professionals
- [BigQuery Release Notes Explorer](https://github.com/ParvathyM155/bigquery-release-explorer): a Flask and GCP dashboard with live search and filtering

</details>

## How I work

- **Benchmark first.** The Holt-Winters forecast was judged against a seasonal-naive baseline, and my from-scratch models were measured against scikit-learn's.
- **Validate the data.** I checked net revenue against the discount formula and resolved mixed date formats before drawing any conclusion.
- **Test assumptions.** Rather than assume promotions lift sales, I ran a driver analysis and reported what it showed.
- **Ship something usable.** Most projects end as a dashboard, a report, or a live demo, not just a notebook.

## Skills

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg">
  <img src="assets/skills-light.svg" alt="A grid of skills against projects, with a dot wherever a skill was used" width="100%">
</picture>

| | |
|---|---|
| **Data analysis** | SQL (MySQL: joins, subqueries, window functions), Python (Pandas, NumPy), Excel (VLOOKUP, INDEX/MATCH, SUMIFS, pivot tables), EDA, statistical analysis |
| **Machine learning and NLP** | scikit-learn, Statsmodels, classification, clustering (KMeans, PCA), time-series forecasting (Holt-Winters), anomaly detection, TF-IDF, spaCy, SHAP |
| **Visualisation and apps** | Streamlit, Plotly, Matplotlib, Seaborn, Power BI, Flask |
| **Platforms and tools** | MySQL, Google BigQuery, Google Cloud Platform, Git, GitHub, Jupyter |

## Experience

| Role | Organisation | Period |
|---|---|---|
| AI and Machine Learning summer internship | Indian Institute of Computing and Technology | Jun to Jul 2026 |
| Data analytics internship (Job Bridge Initiative) | Unlox with Finsentsis | |
| Conversational Data Analysis with LLMs (virtual internship) | VOIS with AICTE, Vodafone Idea Foundation and Edunet Foundation | Sep to Oct 2025 |
| Artificial Intelligence internship | AICTE and Edunet Foundation with IBM SkillsBuild | Jun to Jul 2025 |

**Certifications:** Remote Sensing Data Analytics in Crop Production Forecasting (ISRO-IIRS, Jun 2025) · AI/ML for Geodata Analytics (ISRO-IIRS) · Watson Services, Rapid AI Development (IBM, Sep 2025) · Introduction to Python (IBM, Jan 2025)

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="GitHub activity summary" width="100%">
</picture>

## Contact

I'm looking for data analyst internships. The fastest way to reach me is by email or LinkedIn.

<a href="mailto:parvathym133@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email" height="44"></picture></a>
<a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn" height="44"></picture></a>
