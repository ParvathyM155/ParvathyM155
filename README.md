<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Parvathy M. I turn messy data into clear, useful answers. Data analytics, machine learning, NLP, SQL, forecasting and dashboards, shown as floating windows with a sales forecast chart, a SQL fraud rule, a neural-network classifier and a phishing-email scan." width="100%"></picture>

<a href="#featured-projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-projects-dark.svg"><img src="assets/nav-projects-light.svg" alt="Projects" width="23%"></picture></a> <a href="#skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-skills-dark.svg"><img src="assets/nav-skills-light.svg" alt="Skills" width="23%"></picture></a> <a href="#education-and-training"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-training-dark.svg"><img src="assets/nav-training-light.svg" alt="Education" width="23%"></picture></a> <a href="#contact"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-contact-dark.svg"><img src="assets/nav-contact-light.svg" alt="Contact" width="23%"></picture></a>

<a href="mailto:parvathym133@gmail.com?subject=Hello%20Parvathy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email me" width="32%"></picture></a> <a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn" width="32%"></picture></a> <!-- TODO: replace this link with your portfolio URL when it is ready -->
<a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg"><img src="assets/btn-portfolio-light.svg" alt="Portfolio" width="32%"></picture></a>

</div>

**I work across data analytics, machine learning and NLP.** I enjoy the unglamorous half of analytics: cleaning messy data, finding the question worth asking, and explaining the answer so someone can act on it. I build end-to-end projects, from raw data through SQL and Python analysis to models and dashboards, and I check every result against a baseline before I trust it.

| | |
|---|---|
| **Works with** | Data cleaning, exploratory analysis, SQL, dashboards and reporting, applied machine learning |
| **Core stack** | SQL (MySQL), Python (Pandas, NumPy, scikit-learn), Streamlit, Plotly, Power BI, Excel |
| **Education** | BCA (Hons.), AI and Data Science, Chinmaya Vishwa Vidyapeeth, Ernakulam (expected 2028) |
| **Training** | 4 internships and 3 certifications, including ISRO-IIRS and IBM |
| **Based in** | Thrissur, Kerala, India |

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%"></picture>

</div>

## Featured Projects

Tap a card to open the repository.

<div align="center">

<a href="https://github.com/ParvathyM155/redflag-sql"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-redflag-dark.svg"><img src="assets/card-redflag-light.svg" alt="RedFlag, fraud detection in pure SQL. A graph of accounts with a flagged money-mule chain. Result: 12 fraud patterns. MySQL and window functions." width="49%"></picture></a> <a href="https://github.com/ParvathyM155/retail-sales-forecasting"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-sales-dark.svg"><img src="assets/card-sales-light.svg" alt="Sales forecasting, retail analytics across 8 stores. A line chart with a six-month Holt-Winters forecast. Result: 73K transactions cleaned. Pandas, Holt-Winters, Streamlit." width="49%"></picture></a>

<a href="https://github.com/ParvathyM155/phishing-email-detection"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-phishing-dark.svg"><img src="assets/card-phishing-light.svg" alt="Phishing detection, NLP classification of emails. A flagged email next to a bar chart comparing four classifiers, with the Random Forest highest. Result: 98.41 percent accuracy. TF-IDF and Random Forest." width="49%"></picture></a> <a href="https://github.com/ParvathyM155/AI-Github-Project-Reviewer"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-reviewer-dark.svg"><img src="assets/card-reviewer-light.svg" alt="Project Reviewer, recruiter-style README scoring. A README beside a radar chart of professionalism, hiring appeal and ATS keywords. Result: 3 scores per README. NLP, GitHub API, Streamlit." width="49%"></picture></a>

</div>

**Behind the numbers** (tap to expand)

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

There is more where these came from, including EDA write-ups, dashboards and smaller ML experiments such as [Netflix Data Exploration](https://github.com/ParvathyM155/Netflix_Data_Exploration), [Fake News Detection](https://github.com/ParvathyM155/fake-news-detection) and [SpendDNA](https://github.com/ParvathyM155/SpendDNA--Transaction_Analysis). The full collection is one click away.

<div align="center">

<a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repos-dark.svg"><img src="assets/btn-repos-light.svg" alt="View all repositories" width="350"></picture></a>

</div>

## How I work

I don't follow one fixed path. Each question gets its own route, and a few habits come along whichever route I take.

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/how-1-dark.svg"><img src="assets/how-1-light.svg" alt="1. The question picks the route. Some projects are pure SQL, some are Excel or plain pandas and NumPy, and others need machine learning. I reach for the simplest tool that answers the question." width="100%"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/how-2-dark.svg"><img src="assets/how-2-light.svg" alt="2. Check the data before trusting it. Mixed date formats, duplicates, typos, missing values and inconsistent salary or transaction formats get fixed and verified first, so the analysis rests on data I trust." width="100%"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/how-3-dark.svg"><img src="assets/how-3-light.svg" alt="3. Compare before I conclude. I test alternatives side by side, such as several classifiers on the same metrics, or from-scratch models against scikit-learn, instead of trusting a single result." width="100%"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/how-4-dark.svg"><img src="assets/how-4-light.svg" alt="4. Finish with something usable. Most projects end as a dashboard, an app, a report or a website, not just a notebook." width="100%"></picture>

</div>

## Skills

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg"><img src="assets/skills-light.svg" alt="Skills in six groups. Languages: Python, SQL, R, Java, C, Kotlin. Analysis: data cleaning, SQL, EDA, statistics, joins, window functions, Excel, pivot tables. Visualisation: Power BI, Streamlit, Plotly, Matplotlib, Seaborn, Excel. ML and NLP: scikit-learn, Statsmodels, KMeans, PCA, Holt-Winters, SHAP, TF-IDF, spaCy. Tools: Pandas, NumPy, MySQL, BigQuery, GCP, Git, GitHub, Jupyter. Development: Flask, HTML, CSS, JavaScript, APIs, Android." width="100%"></picture>

</div>

## Education and Training

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/training-dark.svg"><img src="assets/training-light.svg" alt="4 internships, 3 certifications, degree completion expected in 2028." width="100%"></picture>

</div>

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

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg"><img src="assets/divider-light.svg" alt="" width="100%"></picture>

</div>

## Contact

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><img src="assets/banner-light.svg" alt="Let’s turn messy data into clear decisions." width="100%"></picture>

<a href="mailto:parvathym133@gmail.com?subject=Hello%20Parvathy"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email me" width="32%"></picture></a> <a href="https://www.linkedin.com/in/parvathym155"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn" width="32%"></picture></a> <a href="https://github.com/ParvathyM155?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg"><img src="assets/btn-portfolio-light.svg" alt="Portfolio" width="32%"></picture></a>

**parvathym133@gmail.com**

</div>
