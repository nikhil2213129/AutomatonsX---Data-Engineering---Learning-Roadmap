# Data Engineering Roadmap (Beginner) — Start: 2026-03-16

This roadmap is designed for a **complete beginner** starting Data Engineering during an internship.
It prioritizes **steady pace + practical skills** over rushing into too many tools.

---

## How to use this roadmap (important)

### Daily routine (recommended: 1–2 hours/day)
- **SQL (30 min)** — build query muscle (most important skill early)
- **Python (30–60 min)** — small scripts to load/clean data
- **Notes (10 min)** — write what you learned + errors you fixed

### Rule: “Run it, then change it”
Whenever you use a GitHub repo:
1. Run it once successfully.
2. Change ONE thing (dataset, column, schedule, output table, etc.).
3. Write down what you changed and why.

### Your end goal (portfolio + internship relevance)
You will build a small “datacenter-like” pipeline:
- ingest logs/metrics (CSV/JSON)
- load into a database (Postgres)
- transform into reporting tables
- produce a simple summary output (tables, CSV, or a basic dashboard later)

---

## Core resources (GitHub-first)

### Primary course repo (structured)
- **DataTalksClub — Data Engineering Zoomcamp**
  - GitHub search: `DataTalksClub data-engineering-zoomcamp`
  - Use it as your **main curriculum** (step-by-step).

### End-to-end project repo (use later, Weeks 3–4)
Pick ONE:
- **HamzaG737/data-engineering-project**
  - Kafka + Airflow + Spark + Postgres + Docker
- Alternative: **airscholar/e2e-data-engineering**
  - Airflow + Kafka + Spark + Cassandra + Postgres + Docker

> Don’t start with these on Day 1. They are best after you are comfortable with SQL + Python + basic Docker.

### Reference lists (for discovery later)
- `awesome-data-engineering` style lists (use only when you need new tools)

---

## Tool stack to learn (in order)

### Phase 1 (Week 1): Must-have basics
1. **SQL** (Postgres recommended)
2. **Python** (data loading + cleaning)
3. **Git + GitHub** (clone, commit, push, README notes)
4. **Docker basics** (run Postgres locally)

### Phase 2 (Week 2): Professional transformations
5. **dbt** (models, tests, documentation)

### Phase 3 (Weeks 3–4): “Real pipelines”
6. **Airflow** (scheduling + retries + DAG structure)
7. **Streaming or big processing (later)**: Kafka / Spark (only after basics)

---

## Week 1 — Foundations (2026-03-16 → 2026-03-22)

### Goal for Week 1
Be able to:
- write basic SQL queries confidently
- use Python to load CSV/JSON and insert into Postgres
- run Postgres locally (Docker) and connect to it

### Day 1 (2026-03-16) — Setup + first SQL
**Setup**
- Install: Git, Python 3.x, VS Code
- Install Docker Desktop (if allowed on your system)
- Create a GitHub repo for your notes, e.g. `de-learning-notes`

**SQL topics**
- SELECT, WHERE, ORDER BY, LIMIT
- COUNT, DISTINCT

**Practice tasks**
- Create a simple table (example: `server_metrics`)
- Insert 20–50 rows (manual is okay on Day 1)
- Query:
  - top 5 highest CPU rows
  - count rows per host

**Deliverable**
- `notes/day01.md` with:
  - what you installed
  - any errors + fixes
  - 5 SQL queries you wrote

---

### Day 2 (2026-03-17) — JOINs + basic schema thinking
**SQL topics**
- INNER JOIN, LEFT JOIN
- Primary key vs foreign key (basic understanding)

**Practice**
Create two tables:
- `hosts(host_id, hostname, location)`
- `metrics(metric_id, host_id, ts, cpu, mem)`

Write queries:
- metrics joined with hostname
- hosts with no metrics (LEFT JOIN + WHERE metric_id IS NULL)

**Deliverable**
- `notes/day02.md` + SQL snippets you used

---

### Day 3 (2026-03-18) — GROUP BY + aggregates
**SQL topics**
- GROUP BY
- SUM/AVG/MIN/MAX
- HAVING

**Practice queries**
- average CPU per host
- daily average CPU (group by date)
- hosts with avg CPU > threshold (HAVING)

**Deliverable**
- 8–10 aggregate queries saved in notes

---

### Day 4 (2026-03-19) — Python basics for data engineering
**Python topics**
- reading CSV with `csv` module or `pandas`
- reading JSON
- functions + error handling basics

**Practice**
- Create a small CSV like `data/metrics.csv`
- Write a script `load_metrics.py` that:
  - reads CSV
  - prints basic stats (rows, unique hosts, min/max timestamp)

**Deliverable**
- `scripts/load_metrics.py`
- `notes/day04.md`

---

### Day 5 (2026-03-20) — Python → Postgres load (mini ingestion)
**Goal**
Insert data into Postgres from Python.

**Practice**
- Use `psycopg2` or `sqlalchemy` (either is fine)
- Create:
  - table create script
  - Python loader that inserts rows

**Deliverable**
- `scripts/create_tables.sql`
- `scripts/load_to_postgres.py`
- Notes: what connection string means, how you solved connection errors

---

### Day 6 (2026-03-21) — Data cleaning + “idempotency” idea
**Concepts**
- data types (string vs integer vs timestamp)
- null handling
- idempotency (running same job twice should not duplicate)

**Practice**
- Add a unique key (like `(host_id, ts)`)
- Update loader to avoid duplicates (upsert or ignore duplicates)

**Deliverable**
- updated loader + notes about duplicates

---

### Day 7 (2026-03-22) — Weekly mini-review + checkpoint project
**Checkpoint project (small)**
Make a simple pipeline:
1. read CSV/JSON
2. load into Postgres
3. run 3 SQL queries that produce reporting outputs:
   - uptime-like metric (e.g., % rows where status = 'OK')
   - top 10 alerts
   - average CPU per host per day

**Deliverable**
- `README.md` in your notes repo explaining how to run everything

---

## Week 2 — Transformations with dbt (2026-03-23 → 2026-03-29)

### Goal for Week 2
Learn the “company way” to transform data:
- models (SQL files)
- tests (not null, unique)
- documentation + lineage

### Day-by-day (suggested)
**Day 8–9**
- Install dbt (choose dbt-postgres if using Postgres locally)
- Initialize a dbt project
- Create a `staging` model from raw `metrics`

**Day 10–11**
- Create `mart` models:
  - `mart_daily_host_metrics`
  - `mart_top_alerts`

**Day 12**
- Add dbt tests:
  - not_null tests
  - unique tests
  - accepted values (if you have a status column)

**Day 13**
- Generate docs + write good model descriptions

**Day 14**
- Week 2 review: update README with dbt commands:
  - `dbt run`
  - `dbt test`
  - `dbt docs generate`

**Deliverable for Week 2**
- A dbt project folder committed to GitHub with clear docs.

---

## Weeks 3–4 — Orchestration + End-to-end project (2026-03-30 → 2026-04-12)

### Goal
Understand how pipelines run “for real”:
- scheduled runs
- retries
- logging
- backfills
- separation of ingestion vs transformation

### Track A (recommended): Start with Airflow + Postgres only
Before Kafka/Spark:
- Make an Airflow DAG that:
  1. ingests a CSV daily (simulate)
  2. loads into Postgres
  3. runs dbt models
  4. runs data quality checks

### Track B (after you’re comfortable): Full end-to-end repo
Pick one repo (only one):
- `HamzaG737/data-engineering-project` OR `airscholar/e2e-data-engineering`

**What to do with the repo**
1. Run it (don’t change anything)
2. Understand architecture (draw a simple diagram in your notes)
3. Change 1–2 things:
   - add a new column
   - add a new table/model
   - change schedule
   - add a simple data quality check

**Deliverable**
- a `project-notes.md` explaining:
  - components
  - how data flows
  - what you modified
  - how to run it

---

## “Datacenter-style” Mini Project Ideas (choose 1)

### Project 1: Daily Host Health Summary (easy and very relevant)
**Input**
- CSV/JSON containing: `hostname, ts, cpu, mem, disk, status`

**Outputs**
- `daily_host_health` table:
  - avg_cpu, avg_mem, downtime_minutes, alert_count

**Extra (optional)**
- top 10 worst hosts by downtime

---

### Project 2: Alerts Pipeline
**Input**
- alerts stream/file: `ts, hostname, severity, message`

**Outputs**
- `daily_alert_stats` table: counts by severity
- `top_messages` table: most frequent alert messages

---

## Checklist (use this to track progress)

### Foundations
- [ ] I can write JOIN queries without copying from Google
- [ ] I can GROUP BY and use HAVING correctly
- [ ] I can load a CSV into Postgres using Python
- [ ] My load job is idempotent (no duplicates on re-run)

### dbt
- [ ] I created staging and mart models
- [ ] I added tests (not_null, unique)
- [ ] I generated docs and wrote descriptions

### Orchestration / Pipeline thinking
- [ ] I understand retries + scheduling
- [ ] I can explain my pipeline end-to-end
- [ ] I can modify a repo pipeline and make it still run

---

## Notes template (copy for each day)

Create a new file each day: `notes/YYYY-MM-DD.md`

### Template
- **Today’s goal:**
- **What I did:**
- **Commands I ran:**
- **Errors I hit + fixes:**
- **New terms learned:**
- **Tomorrow’s plan:**

---

## If you tell me these 3 details, I will customize this roadmap
1) Can you install **Docker** on your machine (yes/no)?
2) Which do you prefer first: **SQL-first** or **Python-first**?
3) Are you working more with **logs/monitoring** or **business reporting** data?
