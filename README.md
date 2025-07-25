# 🧠 Portal End-Date Query Tool

This project helps analyse and extract metadata from the e-Research portal API. It's useful for identifying expired projects, projects missing end dates, or metadata inconsistencies.

## 📦 Features

- Identify projects with:
  - Empty metadata
  - Projects with no listed PI
  - Expired projects
  - Projects with invalid/ no end date
- Filter results by column (e.g., '--field pi', '-f name', etc.)

## 🚀 How to Run locally

### 1. Clone the repo

```bash
git clone https://gitlab.er.kcl.ac.uk/ops/portal-end-date-query.git
cd portal-end-date-query
```

### 2. Install required files

```bash
poetry install
```

### 3. Run the CLI

```bash
poetry run python portalquery/cli.py expired-projects --field pi
```

## 🚀 How to Run on the ops node

### Run any of the commands below on the ops node:

- sudo expired-projects
- sudo empty-meta-data
- sudo projects-without-pi
- sudo contains-end-date
- sudo invalid-or-no-end-date



