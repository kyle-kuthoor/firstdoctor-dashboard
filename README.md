# FirstDoctor Operations Dashboard

## Overview
An automated Python dashboard that processes daily Excel reports from 
FirstDoctor's call centre team and generates performance visualisations 
for management review.

## What it does
- Parses multi-sheet Excel files with daily patient engagement data
- Extracts and cleans data across 15+ daily sheets automatically
- Tracks KPI progress against monthly targets
- Generates a three-panel dashboard image with one command

## Charts produced
- Daily patient engagement trend
- Engagements by doctor
- KPI progress vs monthly targets (Cx Engagements, Conversions, Consultations)

## Usage
Drop the Excel file in the folder, update the filename in line 4, then:
## Tools
Python, Pandas, Matplotlib, Seaborn, openpyxl

## Context
Built for internal use at FirstDoctor, a telemedicine startup in Sri Lanka.
Patient data is not included in this repository.
