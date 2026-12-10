DIABETES PROGRESSION METRICS
============================

PROJECT OVERVIEW
----------------
This Python project performs descriptive analysis of a diabetes dataset.
It separates records into diabetes and non-diabetes groups, calculates
patient counts and percentages, compares mean BMI and mean blood glucose,
and displays a dashboard with three charts and a summary.

This is a descriptive data-analysis project. It does not diagnose patients
or train a machine-learning prediction model.

FILES
-----
main.py                         Main program; run this file.
cleaning.py                     Loads the CSV and removes duplicate rows.
analysis.py                     Calculates patient statistics and averages.
visualization.py                Creates and displays the dashboard.
diabetes_prediction_dataset.csv Original Kaggle dataset.
requirements.txt                Required Python libraries.
RUN_PROJECT.bat                 Windows launcher.
PREPARE_OFFLINE.bat              Downloads packages for offline installation.

REQUIREMENTS
------------
- Windows 10/11
- Python installed and available as 'py' or 'python'
- Internet for first-time package installation, unless dependencies are
  already installed or an offline wheelhouse is included.

RUN IN VS CODE (INTERNET AVAILABLE)
-----------------------------------
1. Extract the ZIP file to a normal folder (for example, Desktop).
2. Open that folder in Visual Studio Code: File > Open Folder.
3. Open Terminal > New Terminal.
4. Install dependencies:

   py -m pip install --index-url https://pypi.org/simple -r requirements.txt

   If 'py' is unavailable, use:

   python -m pip install --index-url https://pypi.org/simple -r requirements.txt

5. Run the project:

   py main.py

   Or use 'python main.py' if the Python Launcher ('py') is unavailable.

EASIEST WINDOWS METHOD
----------------------
Double-click RUN_PROJECT.bat. It checks whether the libraries are already
available. If not, it installs them from an included wheelhouse folder
(offline mode), or from the official PyPI package index (internet mode).
Then it runs main.py.

PREPARE FOR AN OFFLINE COLLEGE DEMO
-----------------------------------
If the presentation computer may not have internet:
1. On a Windows computer with internet, run PREPARE_OFFLINE.bat.
2. This downloads the required Windows wheel packages into a folder named
   wheelhouse.
3. Keep wheelhouse in the project folder when creating/sharing the ZIP.
4. On the presentation computer, extract the ZIP and double-click
   RUN_PROJECT.bat. It will install from wheelhouse without internet.

For the most reliable offline setup, prepare wheelhouse using the same
Python major/minor version and Windows architecture as the presentation
computer. The college computer previously appeared to use Python 3.14
64-bit; confirm with 'py --version' and 'py -c "import struct; print(struct.calcsize(\'P\')*8)"'.

EXPECTED RESULTS ON THE PROVIDED DATASET
----------------------------------------
The cleaning script removes exact duplicate rows. For the supplied CSV,
the expected cleaned record count is 96,146. The analysis previously
reported:
- Diabetes group: 8,482 records (8.82%)
- Non-diabetes group: 87,664 records (91.18%)
- Mean BMI: 32.00 (diabetes), 26.87 (non-diabetes)
- Mean blood glucose: 194.03 (diabetes), 132.82 (non-diabetes)

Small display differences can occur due to rounding or software versions.

DATASET COLUMNS
---------------
The dataset includes gender, age, hypertension, heart_disease,
smoking_history, bmi, HbA1c_level, blood_glucose_level, and diabetes.
The diabetes column uses 1 for the diabetes group and 0 for the
non-diabetes group.

SOURCE
------
Dataset: https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset
Original project repository: https://github.com/shrutishaw298-ctrl/mini.project_python

DATA CLEANING NOTE
------------------
The current cleaning function removes duplicate rows. It does not implement
an explicit missing-value treatment step.
