<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Parvathy M, Aspiring Data Analyst. A radar sweeps a field of transactions and flags anomalies in orange." width="100%"></picture>

<a href="#projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-projects-dark.svg"><img src="assets/nav-projects-light.svg" alt="Projects"></picture></a> <a href="#skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-skills-dark.svg"><img src="assets/nav-skills-light.svg" alt="Skills"></picture></a> <a href="#journey"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-journey-dark.svg"><img src="assets/nav-journey-light.svg" alt="Journey"></picture></a> <a href="#contact"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-contact-dark.svg"><img src="assets/nav-contact-light.svg" alt="Contact"></picture></a>

</div>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%"></picture>

</div>

**Data analyst in training, focused on fraud analytics, forecasting and NLP.** I'm a BCA (Hons.) student in Artificial Intelligence and Data Science. I build end-to-end analytics projects, from messy source data through SQL and Python analysis to models and dashboards, and I check every result against a baseline before I trust it.

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/counters-dark.svg"><img src="assets/counters-light.svg" alt="200K transactions screened, 12 fraud patterns found, 73K retail transactions analysed, 98.4 percent phishing detection accuracy" width="100%"></picture>

</div>

| | |
|---|---|
| **Looking for** | Data analyst internships |
| **Focus areas** | Fraud and anomaly detection, applied NLP, forecasting, data storytelling |
| **Core stack** | SQL (MySQL), Python (Pandas, NumPy, scikit-learn), Streamlit, Plotly, Power BI, Excel |
| **Education** | BCA (Hons.), AI and Data Science, Chinmaya Vishwa Vidyapeeth, Ernakulam (expected 2028) |
| **Experience** | 4 internships, plus ISRO-IIRS geodata analytics and IBM programs |

## Watch a fraud rule run

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg"><img src="assets/terminal-light.svg" alt="A terminal types out an illustrative SQL query that flags accounts with five or more transactions in ten minutes, then shows sample flagged accounts and the headline result of 12 fraud patterns found in 200,000 simulated transactions." width="100%"></picture>

</div>

That is the idea behind **RedFlag**, my fraud engine built in pure MySQL. The query above is a simplified illustration on made-up rows; the real project covers 12 patterns across 200,000 simulated transactions.

## Projects

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/carousel-dark.svg"><img src="assets/carousel-light.svg" alt="A slideshow of four featured projects: RedFlag, retail analytics and forecasting, phishing email detection, and an AI GitHub project reviewer." width="100%"></picture>

</div>

Open any project below for the problem, the approach, the result and a visual.

<details open>
<summary><b>RedFlag: fraud detection in pure SQL</b> &nbsp;·&nbsp; <code>MySQL</code> <code>window functions</code> <code>subqueries</code></summary>

<br>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/c-net-dark.svg"><img src="assets/c-net-light.svg" alt="A transaction network where a burst of rapid transactions is flagged as velocity fraud and a chain of linked accounts is flagged as a money-mule chain" width="100%"></picture>

</div>

- **Problem:** detect fraud in a large transaction set using SQL alone, with no Python and no ML libraries.
- **Approach:** rule-based detection over 200,000 simulated fintech transactions, using `GROUP BY / HAVING`, correlated subqueries, and window functions (`LAG`, `ROW_NUMBER`).
- **Result:** surfaced **12 distinct fraud patterns**, including velocity fraud, card testing, money-mule chains, and merchant collusion.

[View the code](https://github.com/ParvathyM155/redflag-sql)

</details>

<details>
<summary><b>Retail sales analytics and forecasting</b> &nbsp;·&nbsp; <code>Pandas</code> <code>Statsmodels</code> <code>scikit-learn</code> <code>Streamlit</code></summary>

<br>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/c-bars-dark.svg"><img src="assets/c-bars-light.svg" alt="Category mix and unit price strongly drive revenue, while discount depth and promotions show no measurable effect on units sold" width="100%"></picture>

</div>

- **Problem:** find out what actually drives revenue across 8 stores, and forecast the next six months.
- **Approach:** cleaned 73,000 transactions over two years (mixed date formats, net revenue validated against the discount formula), ran a regression-based driver analysis, forecast with Holt-Winters against a seasonal-naive baseline, and segmented stores into 3 behavioural groups with KMeans and PCA.
- **Result:** promotions and discount depth had **no measurable effect on units sold**, while category mix and unit price drove revenue far more. Delivered as an interactive Streamlit dashboard with region, category and date filters and KPI cards.

[View the code](https://github.com/ParvathyM155/retail-sales-forecasting)

</details>

<details>
<summary><b>Phishing email detection with NLP</b> &nbsp;·&nbsp; <code>scikit-learn</code> <code>TF-IDF</code></summary>

<br>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/c-gauge-dark.svg"><img src="assets/c-gauge-light.svg" alt="Text and metadata features feed a Random Forest classifier, and the gauge swings to 96 percent phishing for an unseen email" width="100%"></picture>

</div>

- **Problem:** classify emails as phishing or legitimate.
- **Approach:** combined TF-IDF text features with URL-count and message-length metadata across 82,486 emails, then trained and compared Logistic Regression, Random Forest, Naive Bayes and a Neural Network on accuracy, precision, recall and F1.
- **Result:** the Random Forest reached **98.41% accuracy**, and a live prediction demo returned 96% confidence on an unseen phishing email.

[View the code](https://github.com/ParvathyM155/phishing-email-detection)

</details>

<details>
<summary><b>AI GitHub Project Reviewer</b> &nbsp;·&nbsp; <code>TextBlob</code> <code>GitHub API</code> <code>Streamlit</code> <code>Plotly</code></summary>

<br>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/c-radar-dark.svg"><img src="assets/c-radar-light.svg" alt="A README is scanned and scored on professionalism, hiring appeal and ATS keyword strength, shown as a radar chart of sample output" width="100%"></picture>

</div>

- **Problem:** give developers recruiter-style feedback on how a project README reads.
- **Approach:** pulled READMEs through the GitHub API and scored them with rule-based NLP (TextBlob) on professionalism, hiring appeal and ATS keyword strength.
- **Result:** a deployed Streamlit app with Plotly visualisations. The radar shows sample output.

[View the code](https://github.com/ParvathyM155/AI-Github-Project-Reviewer)

</details>

<details>
<summary><b>More projects</b> (7 more)</summary>

<br>

- [Netflix Data Exploration](https://github.com/ParvathyM155/Netflix_Data_Exploration): EDA on ~8,800 titles, a TF-IDF recommendation engine, and a live Streamlit dashboard
- [Fake News Detection](https://github.com/ParvathyM155/fake-news-detection): a text-classification pipeline with TF-IDF, embeddings, KNN and Logistic Regression implemented from scratch in NumPy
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

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/marquee-dark.svg"><img src="assets/marquee-light.svg" alt="Skill chips scrolling past: Python, SQL, Pandas, NumPy, scikit-learn, Statsmodels, Streamlit, Plotly, Power BI, Excel, MySQL, BigQuery, GCP, Flask, spaCy, SHAP, TF-IDF, KMeans, Holt-Winters, Git and Jupyter" width="100%"></picture>

</div>

<details>
<summary><b>Full skills list</b></summary>

<br>

| | |
|---|---|
| **Data analysis** | SQL (MySQL: joins, subqueries, window functions), Python (Pandas, NumPy), Excel (VLOOKUP, INDEX/MATCH, SUMIFS, pivot tables), EDA, statistical analysis |
| **Machine learning and NLP** | scikit-learn, Statsmodels, classification, clustering (KMeans, PCA), time-series forecasting (Holt-Winters), anomaly detection, TF-IDF, spaCy, SHAP |
| **Visualisation and apps** | Streamlit, Plotly, Matplotlib, Seaborn, Power BI, Flask |
| **Platforms and tools** | MySQL, Google BigQuery, Google Cloud Platform, Git, GitHub, Jupyter |

</details>

## Journey

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.svg"><img src="assets/timeline-light.svg" alt="Timeline: BCA starts in 2024; ISRO-IIRS geodata analytics and an AICTE AI internship in June 2025; a VOIS internship on conversational data analysis in September 2025; an AI and ML internship at IICT in June 2026; now in the sixth of eight semesters; graduation expected in 2028" width="100%"></picture>

</div>

<details>
<summary><b>Experience and certifications as text</b></summary>

<br>

| Role | Organisation | Period |
|---|---|---|
| AI and Machine Learning summer internship | Indian Institute of Computing and Technology | Jun to Jul 2026 |
| Data analytics internship (Job Bridge Initiative) | Unlox with Finsentsis | |
| Conversational Data Analysis with LLMs (virtual internship) | VOIS with AICTE, Vodafone Idea Foundation and Edunet Foundation | Sep to Oct 2025 |
| Artificial Intelligence internship | AICTE and Edunet Foundation with IBM SkillsBuild | Jun to Jul 2025 |

**Certifications:** Remote Sensing Data Analytics in Crop Production Forecasting (ISRO-IIRS, Jun 2025) · AI/ML for Geodata Analytics (IIRS, ISRO) · Watson Services: Rapid AI Development (IBM, Sep 2025) · Introduction to Python (IBM, Jan 2025)

</details>

## GitHub activity

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img src="assets/stats-light.svg" alt="GitHub activity summary" width="100%"></picture>

</div>

## Contact

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg"><img src="assets/footer-light.svg" alt="Let’s turn messy data into clear decisions. Looking for a data analyst internship." width="100%"></picture>

<a href="mailto:parvathym133@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email me"></picture></a> <a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn"></picture></a> <a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repos-dark.svg"><img src="assets/btn-repos-light.svg" alt="Repositories"></picture></a>

</div>
