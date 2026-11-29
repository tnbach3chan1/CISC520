# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

CISC 520 course project: Frequent Mental Distress (FMD) among U.S. adults using the 2025 BRFSS survey. Work is analysis-only (no build, lint, or test setup). The main artifact is [notebooks/Deliverable2_EDA.ipynb](notebooks/Deliverable2_EDA.ipynb) (EDA + data mining method proposal, organized rubric-first along the course's KDD pipeline); the PDF in `docs/` is the earlier proposal (Deliverable 1) that the notebook re-evaluates. `class_materials/` holds the course slides; proposed methods should stay within what they cover (classification incl. trees/ensembles/neural nets, frequent patterns/association rules, clustering, regression).

## Layout

- `data/raw/` BRFSS `LLCP2025.XPT`, `LLCP2023.ASC` (Git LFS, see `.gitattributes`) and the codebook HTML. `data/processed/brfss_2025.parquet` is what analysis loads. `data/external/state_context_2025.csv` (52 rows: 50 states + DC + PR, keyed by FIPS = `_STATE`) is built by the notebook (§5) from the raw supplementary files.
- `scripts/`: `convert_xpt.py` (XPT -> parquet), `process_parquet.py` (sanity check). The fetch scripts save **untouched raw responses** to `data/raw/`; all parsing happens in the notebook: `fetch_acs.py` (Census ACS 2025 -> `acs_2025_{detailed,subject}.json`), `fetch_bls.py` (BLS LAUS 2025 unemployment via API v1; flat files 403 for scripts -> `bls_laus_2025.json`; annual value is period `M13`, an 11-month average because Oct 2025 was not collected), `fetch_ahr.py` (America's Health Rankings pages -> `data/raw/ahr/<CODE>.html`; values are in embedded JSON, the first block per state is the latest edition; mental_distress/Depression/Physical_distress deliberately excluded as leakage). `data/raw/HPSA_DASHBOARD.csv` (HRSA, 2026-11-26 snapshot) is aggregated in the notebook (Mental Health + Designated, deduped on `HPSA ID`; population share uses Geographic Area HPSAs only because designations overlap).
- `notebooks/Deliverable2_EDA.ipynb` (EDA + method proposal); `notebooks/archive/` keeps earlier versions; `docs/` has the Deliverable 1 PDF; `outputs/figures/` is where the notebook saves plots. Save the notebook executed (`jupyter nbconvert --to notebook --execute --inplace` from `notebooks/`, ~5 min) so graders see outputs.
- Run scripts from the repo root (`python scripts/fetch_acs.py`); run the notebook from `notebooks/`.
- `fetch_acs.py` needs `CENSUS_API_KEY` (env var or gitignored `.env` at the repo root). Never commit the key.
- Python env: `.venv/` (Python 3.14, gitignored). Use `.venv/Scripts/python.exe`; recreate with `py -3.14 -m venv .venv && .venv/Scripts/python.exe -m pip install -r requirements.txt jupyter ipykernel`. `requirements.lock.txt` is a pinned freeze.

## Notebook conventions

- Target: `_MENT14D` is coded 1/2/3/9, not 0/1. `FMD = (_MENT14D == 3)`; rows with 9 are dropped.
- Always report both unweighted and survey-weighted (`_LLCPWT`) statistics; weighted is the population estimate, unweighted is the class balance the models see.
- Special codes (7/9/77/99 = don't know/refused, 88 = none) are recoded per the codebook via a `MISSING` dict; `_BMI5` has two implied decimals.
- Leakage: `MENTHLTH`, `POORHLTH`, `ADDEPEV3` are excluded from predictors. `DECIDE` (difficulty concentrating "because of a physical, mental, or emotional condition") is treated as near-leakage and also excluded from the core set (strongest association, Cramér's V 0.36).
- Every table/figure is followed by a numeric "Finding Fn" markdown cell; the method proposal cites these by number, so renumbering findings means updating §8–§10 too.
- Social-determinant items (`SDLONELY`, `EMTSUPRT`, `LSATISFY`, `SDHBILLS`, `SDHFOOD1`) are asked of only a subset, so they are kept out of the core predictor set (optional sub-analysis only).
- The "Key results at a glance" box (top) and §11.3 (outreach) hard-code numbers and cite Finding numbers; update them whenever a Finding changes. Section headings carry `<a id="secN">` anchors used by the Contents table.
- Findings are cross-sectional associations, not causal claims.
- The notebook source contains non-ASCII characters; open files with `encoding="utf8"` on Windows.
