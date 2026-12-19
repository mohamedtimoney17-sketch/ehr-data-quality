# EHR data quality audit

Which site needs a closer look at weight units?

**Central has 25 non-kg observations out of 160, compared with five at North and three at South. Across all sites 391 of 480 records pass the checks.**

![Weight records flagged for unit review](preview.svg)

[SQL query](analysis.sql) · [Results table](results.csv) · [Python pipeline](run.py)

## Run the analysis

Download and extract the repository, or clone it. Run the following commands in the project folder with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python run.py
```

Open [index.html](index.html) locally in a browser. The report works offline. Change the filter or metric to explore the results. Import [results.csv](results.csv) into a BI tool for further analysis.

## Method

Python loads a generated JSON bundle into SQLite, executes [analysis.sql](analysis.sql) and checks the output before building the HTML report. See [run.py](run.py) for the validation rules.

The generator creates 120 synthetic patients and 480 weight observations. The SQL checks patient references first, then voided observations, missing values and units. Each row gets exactly one status. Investigate references and convert validated units before releasing an extract.

## Interpretation limits

Synthetic FHIR-style data only. The simulation intentionally introduces extra pound-based records at Central. These are valid measurements that need conversion for a kg-only extract. A missing value may be intentional. This is a reporting check, not a FHIR conformance test.

## Data provenance

[Synthetic • fixed seed 27, generated locally](synthetic.py) • Snapshot prepared December 19, 2026.

Portfolio project by Mohamed Timoney. Developed with AI assistance.
