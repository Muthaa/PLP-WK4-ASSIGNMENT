# Week 4 — AI in Software Engineering: *Building Intelligent Software Solutions*

This repository contains the deliverables for the Week 4 assignment. It is organized to match the rubric and includes code, tests, a notebook, and report templates.

## 🧭 Structure
```
ai-in-se-week4/
├── src/
│   ├── task1_sort_manual.py
│   ├── task1_sort_ai.py
│   └── task1_compare_runtime.py
├── tests/
│   ├── login.html
│   └── test_login_selenium.py
├── notebooks/
│   └── task3_breast_cancer_predictive_allocation.ipynb
├── report/
│   ├── report_template.md
│   ├── analysis_task1.md
│   ├── ethical_reflection.md
│   └── bonus_proposal.md
├── data/
│   └── README.md
├── outputs/  # generated artifacts (metrics, plots)
├── .gitignore
├── requirements.txt
└── README.md
```

## ✅ What’s included
- **Task 1 (Code Completion):** Two implementations + a small runtime comparison harness, plus a 200‑word analysis.
- **Task 2 (Automated Testing):** A self-contained login page and Selenium test that exercises valid/invalid logins (no server required).
- **Task 3 (Predictive Analytics):** Jupyter notebook training a Random Forest on the Breast Cancer dataset, saving metrics & a confusion matrix plot.
- **Report Templates:** Markdown files with ready-to-edit answers/sections. Export to PDF when done.

## 🚀 Quickstart
1. **Create a virtual environment & install deps**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Task 1**
   ```bash
   python src/task1_compare_runtime.py
   ```
   Review `report/analysis_task1.md` and adjust if you ran your own benchmarks.

3. **Task 2 (Selenium)**
   - Ensure Chrome is installed.
   - Run the test (uses webdriver-manager to fetch a driver automatically):
     ```bash
     python -m pytest -q tests/test_login_selenium.py
     ```
   - Screenshot the terminal results for your report. If you need headless mode:
     ```bash
     HEADLESS=1 python -m pytest -q tests/test_login_selenium.py
     ```

4. **Task 3 (Notebook)**
   ```bash
   jupyter notebook notebooks/task3_breast_cancer_predictive_allocation.ipynb
   ```
   - Run all cells. Metrics are saved to `outputs/metrics.json` and the confusion matrix to `outputs/confusion_matrix.png`.

5. **Report**
   - Edit `report/report_template.md` (has Q&A + case study prompts prefilled).
   - Export to PDF (e.g., VS Code Markdown PDF, or paste into Google Docs → Export PDF).

## 🧰 Tools Used
- *AI Tools:* GitHub Copilot (reflected in Task 1 comparison narrative).
- *Libraries:* pandas, numpy, scikit-learn, matplotlib, selenium, webdriver-manager, pytest, nbformat.
- *Dataset:* Scikit-learn’s Breast Cancer dataset (drop-in compatible with Kaggle CSV — see `data/README.md`).

## 📹 3‑Minute Demo (guide)
- 0:00–0:45: Task 1 (show both implementations + brief runtime output).
- 0:45–1:45: Task 2 (run pytest, highlight pass/fail assertions).
- 1:45–2:45: Task 3 (run notebook, show metrics and confusion matrix).
- 2:45–3:00: Ethical reflection headline (bias + AIF360 mention) and a teaser of the bonus idea.

---

**Author:** Your Name  
**Course:** Week 4 — AI in Software Engineering  
**Theme:** Building Intelligent Software Solutions
