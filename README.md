# AI Job Hunter

Automated job analysis pipeline using Google's Gemini API. Scrapes job listings, analyzes them, and generates structured reports.

## Features

- **Agent Pipeline** — Multi-step AI pipeline for job data processing
- **Web Scraper** — Extracts job listings from target sources
- **Report Generator** — Reads and analyzes job data into structured JSON reports
- **CV Updater** — Auto-updates resumes based on job requirements

## Setup

```bash
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

## Usage

```bash
python src/agent_pipeline.py
```

## Project Structure

```
├── src/                    # Source code
│   ├── agent_pipeline.py   # Main agent pipeline
│   ├── openclaude_bridge.py
│   ├── read_report.py      # Report reader
│   ├── scraper_test.py     # Web scraper
│   └── update_cv.py        # CV updater
├── docs/                   # Job descriptions & resumes
├── job_analysis_report.json
└── .gitignore
```
