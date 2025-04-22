# 🧠 Portal End-Date Query Tool

This project helps analyse and extract metadata from the e-Research portal API. It's useful for identifying expired projects, projects missing end dates, or metadata inconsistencies.

## 📦 Features

- Identify projects with:
  - Empty metadata
  - Projects with no listed PI
  - Expired projects
  - Projects with invalid/ no end date

- Filter results by column (e.g., '--field pi', '-f name', etc.)

## 🚀 How to Run

### 1. Clone the repo

```bash
git clone https://gitlab.er.kcl.ac.uk/ops/portal-end-date-query.git
cd portal-end-date-query
```

### 2. Install required files

```bash
pip install -r requirements.txt
```

### 3. Update the main() method accordingly (information on the query.py file)

### 4. Run the CLI

```bash
python3 portalquery/cli.py expired-projects --field pi
```

