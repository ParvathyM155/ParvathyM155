<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Parvathy M, Aspiring Data Analyst. A metro map where five coloured lines run together through the stations Raw data, Clean, Explore and Model to the terminus Decision." width="100%"></picture>

<a href="#featured-projects"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-projects-dark.svg"><img src="assets/nav-projects-light.svg" alt="Projects" width="24%"></picture></a><a href="#skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-skills-dark.svg"><img src="assets/nav-skills-light.svg" alt="Skills" width="24%"></picture></a><a href="#education-and-training"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-education-and-training-dark.svg"><img src="assets/nav-education-and-training-light.svg" alt="Education and Training" width="24%"></picture></a><a href="#contact"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav-contact-dark.svg"><img src="assets/nav-contact-light.svg" alt="Contact" width="24%"></picture></a>

<a href="mailto:parvathym155@gmail.com?subject=Hello%20Parvathy"><img src="assets/ticket-email.svg" alt="Email Parvathy: an airmail envelope addressed to parvathym155@gmail.com" width="31%"></a> <a href="https://www.linkedin.com/in/parvathym155"><img src="assets/ticket-linkedin.svg" alt="LinkedIn: a visitor pass for in/parvathym155" width="31%"></a> <!-- TODO: replace this link with your portfolio URL when it is ready -->
<a href="https://github.com/ParvathyM155?tab=repositories"><img src="assets/ticket-portfolio.svg" alt="Portfolio: an admit-one ticket from Raw data to Insight" width="31%"></a>

</div>

**Aspiring data analyst and BCA (Hons.) student in Artificial Intelligence and Data Science.** I enjoy the unglamorous half of analytics: cleaning messy data, finding the question worth asking, and explaining the answer so someone can act on it. I build end-to-end projects, from raw data through SQL and Python analysis to models and dashboards, and I check every result against a baseline before I trust it.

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

Every project is a route: where the data starts, the method in the middle, and what came out at the end. Tap a row to open the repository.

<div align="center">

<a href="https://github.com/ParvathyM155/redflag-sql"><img src="assets/row-redflag.svg" alt="RedFlag, fraud detection in pure SQL. Route: transactions, window functions, fraud flags. Result: 12 fraud patterns found." width="100%"></a>
<a href="https://github.com/ParvathyM155/retail-sales-forecasting"><img src="assets/row-sales.svg" alt="Sales forecasting, retail analytics for 8 stores. Route: sales data, Holt-Winters, forecast. Result: 73K transactions cleaned." width="100%"></a>
<a href="https://github.com/ParvathyM155/phishing-email-detection"><img src="assets/row-phishing.svg" alt="Phishing detection, NLP classification of emails. Route: emails, Random Forest, verdict. Result: 98.41 percent accuracy on 82,486 emails." width="100%"></a>
<a href="https://github.com/ParvathyM155/AI-Github-Project-Reviewer"><img src="assets/row-reviewer.svg" alt="Project Reviewer, recruiter-style README scoring. Route: README, NLP scoring, score. Result: 3 scores per README." width="100%"></a>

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

<a href="https://github.com/ParvathyM155?tab=repositories"><img src="assets/btn-repos.svg" alt="View all repositories" width="330"></a>

</div>

## How I work

I don't follow one fixed path. Each question gets its own route, and a few habits come along whichever route I take.

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/routes-dark.svg"><img src="assets/routes-light.svg" alt="Four different routes, SQL, pandas, TF-IDF and Excel, each with its own methods, all passing through the same checkpoints: the question, checking the data, comparing options, and ending with something usable." width="100%"></picture>

</div>

- **The question picks the route.** Some projects are pure SQL, some are Excel or plain pandas and NumPy, and others need machine learning. I reach for the simplest tool that answers the question.
- **Check the data before trusting it.** Mixed date formats, duplicates, typos, missing values and inconsistent salary or transaction formats get fixed and verified first, so the analysis rests on data I trust.
- **Compare before I conclude.** I test alternatives side by side, such as several classifiers on the same metrics, or from-scratch models against scikit-learn, instead of trusting a single result.
- **Finish with something usable.** Most projects end as a dashboard, an app, a report or a website, not just a notebook.

## Skills

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg"><img src="assets/skills-light.svg" alt="Skills drawn as a metro map with six lines. Languages: Python, SQL, R, Java, C, Kotlin. Analysis: data cleaning, SQL, EDA, statistics, joins, Excel, window functions, pivot tables. Visualisation: Power BI, Streamlit, Plotly, Matplotlib, Seaborn, Excel. ML and NLP: scikit-learn, Statsmodels, KMeans, PCA, Holt-Winters, SHAP, TF-IDF, spaCy. Tools: Pandas, NumPy, MySQL, BigQuery, GCP, Git, GitHub, Jupyter. Development: Flask, HTML, CSS, JavaScript, APIs, Android." width="100%"></picture>

</div>

## Education and Training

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

<img src="assets/banner.svg" alt="Let’s turn messy data into clear decisions." width="100%">

<a href="mailto:parvathym155@gmail.com?subject=Hello%20Parvathy"><img src="assets/ticket-email.svg" alt="Email Parvathy: an airmail envelope addressed to parvathym155@gmail.com" width="31%"></a> <a href="https://www.linkedin.com/in/parvathym155"><img src="assets/ticket-linkedin.svg" alt="LinkedIn: a visitor pass for in/parvathym155" width="31%"></a> <a href="https://github.com/ParvathyM155?tab=repositories"><img src="assets/ticket-portfolio.svg" alt="Portfolio: an admit-one ticket from Raw data to Insight" width="31%"></a>

**parvathym155@gmail.com**

</div>
