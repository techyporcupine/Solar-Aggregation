# A magical program to display solar production data

This repository holds the main parts of a system to pull data from the 100kW Satcon Inverter at Eastern Mennonite University and generate nice graphs that can be put into a Google Slide presentation.

## How it works:

`solar.py` is a Python script that pulls timeseries data from the Satcon inverter and creates a nice customizable chart with its data, exported to `solar_plot.png`

`.github/workflows/hartzler-script.yml` is a GitHub action that runs every 10 minutes and updates the solar_plot.png in this repository. 

`appsscript-template.js` is a template for Google Apps Script that takes the PNG from this repository and can push it to a Google Slide of your choice.

## Requirements:

- Install anything in requirements.txt

## What I learned:
- How to poll an API
- Use pandas to read and modify CSVs (not used in final code)
- Make data plots with matplotlib
- Manipulate and read lists
- Use Github Actions
- Build a Google Apps Script
- Update elements of a Google Slide automatically
- Examples from documentation (matplotlib, etc...) and AI Overview + Stack Overflow were used throughout the project


<br>

# Original Objective: A Magical Program to Aggregate Solar Data at EMU

Pulls data from the Satcon 100kW inverter at Sadie-Hartzler Library using POST requests to the API I found while monitoring network requests. This gets the same data visible in the public graphs, down to 5 minutes.

The two installs on Roselawn and University Commons (UC) do not have an API, so I instead download the CSV files from them (accurate to a minute) and parse them with pandas. It appears they might try to rate limit you and eventually block your IP for an amount of time... I need to look into it more.

## Requirements

- Install `pandas`
- Install `requests`

## Future hopes

- I want to push this data to InfluxDB on a pretty continuous interval and then build a grafana dashboard
- Potentially see if I can somehow find instantaneous power usage for each building