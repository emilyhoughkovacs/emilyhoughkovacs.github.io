---
geometry: "left=0.5in,right=0.5in,top=0.4in,bottom=0.4in"
fontsize: 10pt
colorlinks: true
linkcolor: black
urlcolor: linkblue
header-includes:
  - \definecolor{linkblue}{HTML}{1A56B8}
  - \pagestyle{empty}
  - \setlength{\parindent}{0pt}
  - \setlength{\parskip}{1pt}
  - \renewcommand{\baselinestretch}{1.0}
  - \usepackage{etoolbox}
  - \makeatletter
  - \patchcmd{\section}{\Large}{\normalsize\bfseries\MakeUppercase}{}{}
  - \patchcmd{\@startsection}{3.5ex \@plus -1ex \@minus -.2ex}{0.6ex \@plus -.2ex}{}{}
  - \patchcmd{\@startsection}{2.3ex \@plus.2ex}{0.1ex}{}{}
  - \makeatother
  - \def\tightlist{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}\setlength{\topsep}{0pt}}
---

\begin{center}
{\Large \textbf{Emily Hough-Kovacs}} \\[1pt]
+1 (603) 484-2534 \ \textbar\ San Francisco, CA \ \textbar\ emilyhoughkovacs@gmail.com \\
linkedin.com/in/emilyhoughkovacs \ \textbar\ www.emilyhk.com \ \textbar\ github.com/emilyhoughkovacs
\end{center}

## Summary

Senior data scientist with 10+ years turning large-scale product data into the metrics, models, and decisions teams act on, at Reddit, Meta, and Spotify. Partners across product, engineering, and business to build ETL pipelines, define source-of-truth metrics, and deliver ML-driven insights, with the statistical judgment to know which numbers to trust.

## Projects

**[research-watcher](https://github.com/emilyhoughkovacs/research-watcher)** --- daily LLM pipeline (Python, Claude API, GitHub Actions) that ranks and summarizes new AI papers. \
**[Agentic Customer Behavior Simulator](https://github.com/emilyhoughkovacs/blok-persona-clustering)** --- persona-based agents model real customer purchase intent and behavior. \
**[Build Your Own LLM](https://emilyhk.com/llm-workshop)** --- writeup from a hands-on workshop building a GPT-style model from scratch (PyTorch). \
**Semantle** --- in-progress rebuild of a word-guessing game (Python, gensim, FastAPI): word2vec + cosine similarity. \
**Playlistr** --- playlist generator (Python, MongoDB): NMF over Rap Genius song metadata surfaces similar songs.

## Experience

**Reddit** --- Senior Data Scientist (Contract), Ads Marketplace \hfill March 2026 -- October 2026

- Built two Airflow ETL pipelines powering an internal dashboard for ads data amendments and make-goods.
- Owned data science for identity matching and attribution, developing its metric taxonomy; validated engineering's opportunity sizing against source data.
- Built a supply-and-demand dashboard tracking contextual ad-to-post relevance across the ads marketplace.

**Meta** --- Senior Data Scientist, Reality Labs \hfill July 2024 -- August 2025

- Built and evaluated a random forest ensemble predicting user purchase intent, assessing performance tradeoffs.
- Built long-range forecasts for Lifestyle and Entertainment teams' key metrics, informing roadmap and resourcing decisions.
- Ran observational analyses of MR vs.\ fully immersive VR effectiveness, quantifying the impact of physical space on user engagement.

**Spotify** --- Data Scientist \hfill Aug 2022 -- March 2024 \
\mbox{}\hfill May 2016 -- May 2021

- Pioneered the metrics suite for the creator side of the two-sided music marketplace, adopted as the source of truth across creator-facing teams.
- Built several internal data pipelines end to end, first as one of the earliest users of an engineer-built cron and Python scheduler, later in Luigi, Spotify's open-source pipeline framework.
- Built and maintained data pipelines (Luigi with YAML configs, BigQuery scheduled queries) and Tableau dashboards end to end, tracking performance of products and internal tooling.
- Built monitoring for time-to-delivery of podcast content, surfacing supply-chain bottlenecks for podcast partnerships.
- Built and maintained Tableau dashboards tracking performance of products and internal tooling.
- Produced creator-side insights (top editorial tracks, artists, albums) for Spotify Wrapped '22 and '23, which engaged 156M and 225M+ users.

**Capitol Records, Universal Music Group** --- Data Scientist \hfill November 2021 -- June 2022

- Designed, tested, and implemented metric to measure catalogue consumption for legacy artists.
- Harnessed Shazam data to identify emerging cities in international markets, an observational analysis informing A\&R investment.

**Tumblr** --- Product Analyst \hfill September 2014 -- October 2015

- Extracted business insights for a platform serving 250M+ blogs and 60M+ posts/day; automated reporting and built a Flask app to run and email ad-hoc Hive jobs.

## Education

**Barnard College, Columbia University** --- B.A., Mathematics / Computer Science \hfill May 2014

## Skills \& Tools

**Languages \& Libraries:** Python (pandas, NumPy, scikit-learn, statsmodels, matplotlib), SQL (expert) \
**Data Platforms \& Pipelines:** GCP BigQuery (incl. scheduled queries), PostgreSQL, Hive, HDFS, Airflow, Luigi (YAML-configured pipelines), GitHub Actions, ETL \
**Statistics \& Measurement:** statistical modeling, hypothesis testing, observational impact analysis, metric design \& source-of-truth definitions, model evaluation \
**Communication:** Tableau, dashboards, stakeholder-facing analysis for technical and non-technical audiences \
**AI / ML Tooling:** Claude Code (skills, hooks, subagents), LLM APIs (OpenAI, Anthropic), embeddings \& vector search, Cursor \
**Engineering:** Git, GitHub, Flask
