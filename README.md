<div align="center">

<img src="assets/hero.svg" alt="Parvathy M. BCA (H), AI and Data Science. Machine learning, NLP, SQL, data analytics and explainable AI." width="100%">

<br>

<a href="mailto:parvathym133@gmail.com?subject=Hello%20Parvathy"><img src="assets/btn-email.svg" alt="Email Parvathy at parvathym133@gmail.com" width="32%"></a>
<a href="https://www.linkedin.com/in/parvathym155"><img src="assets/btn-linkedin.svg" alt="Parvathy on LinkedIn, in/parvathym155" width="32%"></a>
<!-- TODO: replace "#" below with your portfolio URL once it is ready -->
<a href="#"><img src="assets/btn-portfolio.svg" alt="Portfolio, coming soon" width="32%"></a>

<br>

[**Projects**](#featured-projects) &nbsp;·&nbsp; [**Skills**](#skills) &nbsp;·&nbsp; [**How I work**](#how-i-work) &nbsp;·&nbsp; [**Internships**](#internships) &nbsp;·&nbsp; [**Certifications**](#certifications) &nbsp;·&nbsp; [**Contact**](#contact)

</div>

<br>

I work across data analytics and machine learning, and I enjoy the unglamorous half of the job: cleaning messy data, finding the question worth asking, and explaining the answer so someone can act on it. I build end-to-end projects, from raw data through SQL and Python analysis to models, NLP and dashboards, and I check every result against a baseline before I trust it.

| | |
|---|---|
| **Works with** | Data cleaning, exploratory analysis, SQL, dashboards and reporting, applied machine learning, NLP |
| **Core stack** | SQL (MySQL), Python (Pandas, NumPy, scikit-learn), Streamlit, Plotly, Power BI, Excel |
| **Training** | 4 internships and 4 certifications, including ISRO-IIRS and IBM |
| **Based in** | Thrissur, Kerala, India |

## Featured Projects

Each card links to its repository. The collapsible notes below give the problem, approach and result behind every number.

<div align="center">

<a href="https://github.com/ParvathyM155/redflag-sql"><img src="assets/card-redflag.svg" alt="RedFlag, fraud detection in pure SQL. 12 fraud patterns across 200,000 transactions." width="49%"></a>
<a href="https://github.com/ParvathyM155/retail-sales-forecasting"><img src="assets/card-sales.svg" alt="Retail Sales Forecasting. 73,000 transactions cleaned and analysed." width="49%"></a>
<a href="https://github.com/ParvathyM155/phishing-email-detection"><img src="assets/card-phishing.svg" alt="Phishing Email Detection. 98.41 percent accuracy on 82,486 emails." width="49%"></a>
<a href="https://github.com/ParvathyM155/AI-Github-Project-Reviewer"><img src="assets/card-reviewer.svg" alt="AI GitHub Project Reviewer. Three scores per README." width="49%"></a>

</div>

<br>

<details>
<summary><b>RedFlag: fraud detection in pure SQL</b> &nbsp;·&nbsp; <code>MySQL</code> <code>window functions</code> <code>subqueries</code></summary>

<br>

- **Problem:** detect fraud in a large transaction set using SQL alone, with no Python and no ML libraries.
- **Approach:** rule-based detection over 200,000 simulated fintech transactions, using `GROUP BY / HAVING`, correlated subqueries, and window functions (`LAG`, `ROW_NUMBER`).
- **Result:** surfaced **12 distinct fraud patterns**, including velocity fraud, card testing, money-mule chains, and merchant collusion.

[View the code](https://github.com/ParvathyM155/redflag-sql)

</details>

<details>
<summary><b>Retail sales analytics and forecasting</b> &nbsp;·&nbsp; <code>Pandas</code> <code>Statsmodels</code> <code>scikit-learn</code> <code>Streamlit</code></summary>

<br>

- **Problem:** find out what actually drives revenue across 8 stores, and forecast the next six months.
- **Approach:** cleaned 73,000 transactions over two years (mixed date formats, net revenue validated against the discount formula), ran a regression-based driver analysis, forecast with Holt-Winters against a seasonal-naive baseline, and segmented stores into 3 behavioural groups with KMeans and PCA.
- **Result:** promotions and discount depth had **no measurable effect on units sold**, while category mix and unit price drove revenue far more. Delivered as an interactive Streamlit dashboard with region, category and date filters and KPI cards.

[View the code](https://github.com/ParvathyM155/retail-sales-forecasting)

</details>

<details>
<summary><b>Phishing email detection with NLP</b> &nbsp;·&nbsp; <code>scikit-learn</code> <code>TF-IDF</code></summary>

<br>

- **Problem:** classify emails as phishing or legitimate.
- **Approach:** combined TF-IDF text features with URL-count and message-length metadata across 82,486 emails, then trained and compared Logistic Regression, Random Forest, Naive Bayes and a Neural Network on accuracy, precision, recall and F1.
- **Result:** the Random Forest reached **98.41% accuracy**, and a live prediction demo returned 96% confidence on an unseen phishing email.

[View the code](https://github.com/ParvathyM155/phishing-email-detection)

</details>

<details>
<summary><b>AI GitHub Project Reviewer</b> &nbsp;·&nbsp; <code>TextBlob</code> <code>GitHub API</code> <code>Streamlit</code> <code>Plotly</code></summary>

<br>

- **Problem:** give developers recruiter-style feedback on how a project README reads.
- **Approach:** pulled READMEs through the GitHub API and scored them with rule-based NLP (TextBlob) on professionalism, hiring appeal and ATS keyword strength.
- **Result:** a deployed Streamlit app with Plotly visualisations.

[View the code](https://github.com/ParvathyM155/AI-Github-Project-Reviewer)

</details>

There is more where these came from, including EDA write-ups, dashboards and smaller ML experiments such as [Netflix Data Exploration](https://github.com/ParvathyM155/Netflix_Data_Exploration), [Fake News Detection](https://github.com/ParvathyM155/fake-news-detection) and [SpendDNA](https://github.com/ParvathyM155/SpendDNA--Transaction_Analysis). The full collection is on my [repositories page](https://github.com/ParvathyM155?tab=repositories).

## Skills

<div align="center">

<img src="assets/skills.svg" alt="Skills grouped into six areas. Data analysis and SQL: SQL (MySQL), window functions, joins and subqueries, data cleaning, EDA, statistical analysis, Pandas, NumPy, Excel, RDBMS. Machine learning: scikit-learn, supervised classification, predictive analytics, feature engineering, anomaly detection, Statsmodels, KMeans, PCA, Holt-Winters. NLP and explainable AI: TF-IDF, spaCy, Sentence Transformers, TextBlob, SHAP. Visualisation and reporting: Power BI, Streamlit, Plotly, Matplotlib, Seaborn, Excel dashboards. Languages: Python, SQL, R, Java, C, Kotlin. Tools and development: Git, GitHub, Jupyter, MySQL Workbench, BigQuery, GCP, Flask, HTML, CSS, JavaScript, REST APIs, Android with Jetpack Compose." width="100%">

</div>

## How I work

I don't follow one fixed path. Each question gets its own route, and a few habits come along whichever route I take.

<div align="center">

<img src="assets/workflow.svg" alt="Four habits. One: the question picks the route, using the simplest tool that answers it. Two: check the data before trusting it. Three: compare before concluding. Four: finish with something usable, such as a dashboard, app, report or site." width="100%">

</div>

## Internships

- **AI and Machine Learning Intern** · Indian Institute of Computing and Technology (IICT) · *Jun to Jul 2026*
- **Virtual Intern, Conversational Data Analysis with LLMs** · VOIS, with AICTE, Vodafone Idea Foundation and Edunet Foundation · *Sep to Oct 2025*
- **Artificial Intelligence Intern** · AICTE and Edunet Foundation with IBM SkillsBuild · *Jun to Jul 2025 (6 weeks)*
- **Data Analytics Intern** · Unlox with Finsentsis (Job Bridge Initiative, Unlox Edge certification)

## Certifications

- **Remote Sensing Data Analytics in Crop Production Forecasting** · ISRO, Indian Institute of Remote Sensing (IIRS), Dehradun · *Jun 2025*
- **AI/ML for Geodata Analytics** · ISRO, IIRS, Dehradun
- **Watson Services (Rapid AI Development)** · IBM · *Sep 2025*
- **Introduction to Python** · IBM Career Education Program · *Jan 2025*

## GitHub Activity

<div align="center">

<a href="https://github.com/ParvathyM155?tab=repositories"><img src="assets/stats.svg" alt="GitHub activity summary: number of public repositories and main languages, updated automatically" width="100%"></a>

</div>

## Contact

<div align="center">

<img src="assets/quote.svg" alt="Clean data, honest models, clear decisions. Every dataset has a question worth asking." width="100%">

<a href="mailto:parvathym133@gmail.com?subject=Hello%20Parvathy"><img src="assets/btn-email.svg" alt="Email Parvathy at parvathym133@gmail.com" width="32%"></a>
<a href="https://www.linkedin.com/in/parvathym155"><img src="assets/btn-linkedin.svg" alt="Parvathy on LinkedIn, in/parvathym155" width="32%"></a>
<a href="https://github.com/ParvathyM155?tab=repositories"><img src="assets/btn-github.svg" alt="All repositories on GitHub" width="32%"></a>

</div>
