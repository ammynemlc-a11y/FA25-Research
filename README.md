# FA25-Research

Understanding the dynamics of skill demands in the U.S. STEM jobs from LinkedIn data

## Project Overview

**Goal:** 
This project aims to build a reproducible, end-to-end data pipeline to:

1. Collect LinkedIn job postings at scale

2. Extract and normalize technical skill requirements

3. Analyze how skill demands vary by company size, geography, and industry

4. Identify gaps between workforce expectations and academic preparation

This project leverages the [JobSpy](https://github.com/speedyapply/JobSpy) Python package to scrape job postings and uses Gemini API for NLP-based skill extraction and clustering.

---

## Research Context

This work is part of an undergraduate research project at Indiana University Bloomington aimed at analyzing real-world job market data to support curriculum design and examine whether university programs are preparing students for the rapidly evolving expectations of industry employers.

**Key Objectives:**
- Collect large-scale LinkedIn job posting data
- Extract technical skills using natural language processing
- Cluster similar skill terms to reduce redundancy
- Compare trends by company size, industry, and geography

---

## Tools and Technologies

- **JobSpy** – Web scraping package for LinkedIn and other job boards  
- **Python** – Core programming language for data collection and analysis  
- **Gemini API** – For parsing and identifying key skills from job descriptions  
- **pandas**, **scikit-learn**, **matplotlib** – For data cleaning, clustering, and visualization  

---

## Acknowledgement

This research builds on the open-source project **JobSpy Backend**, originally developed as a RESTful API built with FastAPI that scrapes job postings from platforms such as LinkedIn, Indeed, and ZipRecruiter.

