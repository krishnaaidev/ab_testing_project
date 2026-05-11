# A/B Testing Project – Website Traffic Optimization

A complete, scientifically rigorous A/B testing project that compares two website versions (Control vs Treatment) on conversion rate and session duration. Includes hypothesis testing (z-test, t-test), effect sizes, power analysis, confidence intervals, and visual reports.

## Features
- Simulates realistic web traffic data (or can load real CSV)
- Two statistical tests: proportions (conversion) and means (session duration)
- Generates a professional markdown report and plots
- Calculates lift, confidence intervals, Cohen's d, statistical power
- Ready to push to GitHub and run in VSCode

## Setup & Run

```bash
# Clone or create folder
git clone https://github.com/YOUR_USERNAME/ab_testing_project.git
cd ab_testing_project

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the analysis
python src/ab_test_analysis.py