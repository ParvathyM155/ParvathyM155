![Parvathy M, Aspiring Data Analyst](assets/hero-dark.svg#gh-dark-mode-only)
![Parvathy M, Aspiring Data Analyst](assets/hero-light.svg#gh-light-mode-only)

**Data analyst in training, focused on fraud analytics, forecasting and NLP.**

I'm a BCA (Hons.) student in Artificial Intelligence and Data Science. I build end-to-end analytics projects, from messy source data through SQL and Python analysis to models and dashboards, and I check every result against a baseline before I trust it.

[<img src="assets/status-dark.svg#gh-dark-mode-only" alt="Open to work" height="44"><img src="assets/status-light.svg#gh-light-mode-only" alt="Open to work" height="44">](mailto:parvathym133@gmail.com)
[<img src="assets/btn-email-dark.svg#gh-dark-mode-only" alt="Email" height="44"><img src="assets/btn-email-light.svg#gh-light-mode-only" alt="Email" height="44">](mailto:parvathym133@gmail.com)
[<img src="assets/btn-linkedin-dark.svg#gh-dark-mode-only" alt="LinkedIn" height="44"><img src="assets/btn-linkedin-light.svg#gh-light-mode-only" alt="LinkedIn" height="44">](https://www.linkedin.com/in/parvathym155)
[<img src="assets/btn-repos-dark.svg#gh-dark-mode-only" alt="Repositories" height="44"><img src="assets/btn-repos-light.svg#gh-light-mode-only" alt="Repositories" height="44">](https://github.com/ParvathyM155?tab=repositories)

## Highlights

![200K transactions screened for fraud, 12 fraud patterns found with SQL alone, 73K retail transactions analysed, 98.4% phishing detection accuracy](assets/kpi-dark.svg#gh-dark-mode-only)
![200K transactions screened for fraud, 12 fraud patterns found with SQL alone, 73K retail transactions analysed, 98.4% phishing detection accuracy](assets/kpi-light.svg#gh-light-mode-only)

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

![A transaction network where a burst of rapid transactions is flagged as velocity fraud and a chain of linked accounts is flagged as a money-mule chain](assets/c-net-dark.svg#gh-dark-mode-only)
![A transaction network where a burst of rapid transactions is flagged as velocity fraud and a chain of linked accounts is flagged as a money-mule chain](assets/c-net-light.svg#gh-light-mode-only)

- **Problem:** detect fraud in a large transaction set using SQL alone, with no Python and no ML libraries.
- **Approach:** rule-based detection over 200,000 simulated fintech transactions, using `GROUP BY / HAVING`, correlated subqueries, and window functions (`LAG`, `ROW_NUMBER`).
- **Result:** surfaced **12 distinct fraud patterns**, including velocity fraud, card testing, money-mule chains, and merchant collusion.

[View the code](https://github.com/ParvathyM155/redflag-sql)

### Retail sales analytics and forecasting
`Python` `Pandas` `Statsmodels` `scikit-learn` `Streamlit` `Plotly`

![Category mix and unit price strongly drive revenue, while discount depth and promotions show no measurable effect on units sold](assets/c-bars-dark.svg#gh-dark-mode-only)
![Category mix and unit price strongly drive revenue, while discount depth and promotions show no measurable effect on units sold](assets/c-bars-light.svg#gh-light-mode-only)

- **Problem:** find out what actually drives revenue across 8 stores, and forecast the next six months.
- **Approach:** cleaned 73,000 transactions over two years (mixed date formats, net revenue validated against the discount formula), ran a regression-based driver analysis, forecast with Holt-Winters against a seasonal-naive baseline, and segmented stores into 3 behavioural groups with KMeans and PCA.
- **Result:** promotions and discount depth had **no measurable effect on units sold**, while category mix and unit price drove revenue far more. Delivered as an interactive Streamlit dashboard with region, category, and date filters and KPI cards.

[View the code](https://github.com/ParvathyM155/retail-sales-forecasting)

### Phishing email detection with NLP
`Python` `scikit-learn` `TF-IDF`

![Text and metadata features feed a Random Forest classifier, and the gauge swings to 96 percent phishing for an unseen email](assets/c-gauge-dark.svg#gh-dark-mode-only)
![Text and metadata features feed a Random Forest classifier, and the gauge swings to 96 percent phishing for an unseen email](assets/c-gauge-light.svg#gh-light-mode-only)

- **Problem:** classify emails as phishing or legitimate.
- **Approach:** combined TF-IDF text features with URL-count and message-length metadata across 82,486 emails, then trained and compared Logistic Regression, Random Forest, Naive Bayes, and a Neural Network on accuracy, precision, recall, and F1.
- **Result:** the Random Forest reached **98.41% accuracy**, and a live prediction demo returned 96% confidence on an unseen phishing email.

[View the code](https://github.com/ParvathyM155/phishing-email-detection)

### AI GitHub Project Reviewer
`Python` `TextBlob` `GitHub API` `Streamlit` `Plotly`

![A README is scanned and scored on professionalism, hiring appeal and ATS keyword strength, shown as a radar chart of sample output](assets/c-radar-dark.svg#gh-dark-mode-only)
![A README is scanned and scored on professionalism, hiring appeal and ATS keyword strength, shown as a radar chart of sample output](assets/c-radar-light.svg#gh-light-mode-only)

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

![A grid of skills against projects, with a dot wherever a skill was used](assets/skills-dark.svg#gh-dark-mode-only)
![A grid of skills against projects, with a dot wherever a skill was used](assets/skills-light.svg#gh-light-mode-only)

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

![GitHub activity summary](assets/stats-dark.svg#gh-dark-mode-only)
![GitHub activity summary](assets/stats-light.svg#gh-light-mode-only)

## Contact

I'm open to data analyst internships and entry-level roles. The fastest way to reach me is by email or LinkedIn.

[<img src="assets/btn-email-dark.svg#gh-dark-mode-only" alt="Email" height="44"><img src="assets/btn-email-light.svg#gh-light-mode-only" alt="Email" height="44">](mailto:parvathym133@gmail.com)
[<img src="assets/btn-linkedin-dark.svg#gh-dark-mode-only" alt="LinkedIn" height="44"><img src="assets/btn-linkedin-light.svg#gh-light-mode-only" alt="LinkedIn" height="44">](https://www.linkedin.com/in/parvathym155)
