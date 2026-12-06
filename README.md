<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Parvathy M, Aspiring Data Analyst. An animated analysis notebook draws a rising trend line and a bar chart. Open to data analyst internships." width="100%"></picture>

<a href="mailto:parvathym155@gmail.com?subject=Hello%20Parvathy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email me"></picture></a> <a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn"></picture></a> <!-- TODO: replace this link with your portfolio URL when it is ready -->
<a href="https://github.com/ParvathyM155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg"><img src="assets/btn-portfolio-light.svg" alt="Portfolio"></picture></a>

<a href="#featured-projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-projects-dark.svg"><img src="assets/nav-projects-light.svg" alt="Projects"></picture></a> <a href="#skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-skills-dark.svg"><img src="assets/nav-skills-light.svg" alt="Skills"></picture></a> <a href="#experience"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-experience-dark.svg"><img src="assets/nav-experience-light.svg" alt="Experience"></picture></a> <a href="#contact"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-contact-dark.svg"><img src="assets/nav-contact-light.svg" alt="Contact"></picture></a>

</div>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%"></picture>

</div>

**Aspiring data analyst and BCA (Hons.) student in Artificial Intelligence and Data Science.** I enjoy the unglamorous half of analytics: cleaning messy data, finding the question worth asking, and explaining the answer so someone can act on it. I build end-to-end projects, from raw data through SQL and Python analysis to models and dashboards, and I check every result against a baseline before I trust it.

| | |
|---|---|
| **Looking for** | Data analyst internships |
| **Works with** | Data cleaning, exploratory analysis, SQL, dashboards and reporting, applied machine learning |
| **Core stack** | SQL (MySQL), Python (Pandas, NumPy, scikit-learn), Streamlit, Plotly, Power BI, Excel |
| **Education** | BCA (Hons.), AI and Data Science, Chinmaya Vishwa Vidyapeeth, Ernakulam (expected 2028) |
| **Experience** | 4 internships and 3 certifications, including ISRO-IIRS and IBM |
| **Based in** | Thrissur, Kerala, India |

## Featured Projects

A few of the projects I'm proudest of. Tap a card to open the repository, or read the story behind each one underneath.

<div align="center">

<a href="https://github.com/ParvathyM155/redflag-sql"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-redflag-dark.svg"><img src="assets/card-redflag-light.svg" alt="RedFlag: fraud detection in pure SQL. 12 fraud patterns across 200K simulated transactions." width="48%"></picture></a>
<a href="https://github.com/ParvathyM155/retail-sales-forecasting"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-retail-dark.svg"><img src="assets/card-retail-light.svg" alt="Retail sales forecasting: 73K transactions cleaned and a 6-month forecast." width="48%"></picture></a>
<a href="https://github.com/ParvathyM155/phishing-email-detection"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-phishing-dark.svg"><img src="assets/card-phishing-light.svg" alt="Phishing email detection: 98.41 percent accuracy on 82,486 emails." width="48%"></picture></a>
<a href="https://github.com/ParvathyM155/AI-Github-Project-Reviewer"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-reviewer-dark.svg"><img src="assets/card-reviewer-light.svg" alt="AI Project Reviewer: scores a GitHub README the way a recruiter would read it." width="48%"></picture></a>

</div>

**Behind the numbers** (tap to expand)

<details>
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

There is more where these came from, including EDA write-ups, dashboards and smaller ML experiments such as [Netflix Data Exploration](https://github.com/ParvathyM155/Netflix_Data_Exploration), [Fake News Detection](https://github.com/ParvathyM155/fake-news-detection) and [SpendDNA](https://github.com/ParvathyM155/SpendDNA--Transaction_Analysis). The full collection is one click away.

<div align="center">

<a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repos-dark.svg"><img src="assets/btn-repos-light.svg" alt="View all repositories"></picture></a>

</div>

## How I work

Across my projects, the same habits show up:

- **Clean before I analyse.** Mixed date formats, duplicates, typos, missing values and inconsistent salary or transaction formats get fixed and checked first, so the analysis rests on data I trust.
- **Compare before I conclude.** I test alternatives side by side, such as several classifiers on the same metrics, or from-scratch models against scikit-learn, instead of trusting a single result.
- **Use the simplest tool that works.** Some projects are pure SQL, some are Excel or plain pandas and NumPy, and others need machine learning. The question decides the tool.
- **Finish with something usable.** Most projects end as a dashboard, an app, a report or a website, not just a notebook.

## Skills

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/marquee-dark.svg"><img src="assets/marquee-light.svg" alt="Skill chips scrolling past: Python, SQL, Pandas, NumPy, scikit-learn, Statsmodels, Streamlit, Plotly, Power BI, Excel, MySQL, BigQuery, GCP, Flask, spaCy, SHAP, TF-IDF, KMeans, Holt-Winters, Git and Jupyter" width="100%"></picture>

</div>

<details open>
<summary><b>Full skills list</b></summary>

<br>

| | |
|---|---|
| **Languages** | Python, SQL (MySQL), R, Java, C, Kotlin |
| **Data analysis** | Data cleaning and preprocessing, EDA, statistical analysis, SQL (joins, subqueries, window functions), Excel (VLOOKUP, INDEX/MATCH, SUMIFS/COUNTIFS, pivot tables) |
| **Visualisation and dashboards** | Power BI, Streamlit, Plotly, Matplotlib, Seaborn |
| **Machine learning and NLP** | scikit-learn, Statsmodels, classification, clustering (KMeans, PCA), time-series forecasting (Holt-Winters), anomaly detection, feature engineering, SHAP, TF-IDF, spaCy, Sentence Transformers |
| **Tools and platforms** | Pandas, NumPy, MySQL and MySQL Workbench, Google BigQuery, GCP, Git, GitHub, Jupyter |
| **Development** | Flask, HTML, CSS, JavaScript, API integration, Android (Jetpack Compose) |

</details>

## Experience

### Internships

- **AI and Machine Learning Intern** · Indian Institute of Computing and Technology (IICT) · *Jun to Jul 2026*
- **Virtual Intern, Conversational Data Analysis with LLMs** · VOIS, with AICTE, Vodafone Idea Foundation and Edunet Foundation · *Sep to Oct 2025*
- **Artificial Intelligence Intern** · AICTE and Edunet Foundation with IBM SkillsBuild · *Jun to Jul 2025 (6 weeks)*
- **Data Analytics Intern** · Unlox with Finsentsis (Job Bridge Initiative, Unlox Edge certification)

### Certifications

**Data analytics (highest relevance)**

- **Remote Sensing Data Analytics in Crop Production Forecasting** · ISRO, Indian Institute of Remote Sensing (IIRS), Dehradun · *Jun 2025*
- **AI/ML for Geodata Analytics** · ISRO, IIRS, Dehradun

**Programming foundation**

- **Introduction to Python** · IBM Career Education Program · *Jan 2025*

### Education

- **BCA (Hons.), Artificial Intelligence and Data Science** · Chinmaya Vishwa Vidyapeeth, Ernakulam · *2024 to 2028 (expected)*

## GitHub activity

<div align="center">

<a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img src="assets/stats-light.svg" alt="GitHub activity summary: number of public repositories and main languages, updated automatically" width="100%"></picture></a>

</div>

## Contact

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg"><img src="assets/footer-light.svg" alt="Let’s turn messy data into clear decisions. Open to data analyst internships." width="100%"></picture>

<a href="mailto:parvathym155@gmail.com?subject=Hello%20Parvathy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email me"></picture></a> <a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn"></picture></a> <!-- TODO: replace this link with your portfolio URL when it is ready -->
<a href="https://github.com/ParvathyM155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg"><img src="assets/btn-portfolio-light.svg" alt="Portfolio"></picture></a>

<br>

**parvathym155@gmail.com**


</div>
