Data Analytics Demo
======================



# Table of Contents
TÄMÄ PITTÄÄ PÄIVITTÄÄ SITTEN LOPUKSI
- [Introduction](#introduction)
- [Data Preparation](#data-preparation)
- [Academic References](#academic-references)
- [Analysis Methods](#analysis-methods)
- [Visualization](#visualization)
- [Conclusion](#conclusion)

# Introduction

This section provides an overview of the purpose and scope of the Data Analytics Demo. The repository showcases Python-based data analytics techniques, with a focus on financial statement analysis. Authored by Ville Nurminen, the project is intended solely for demonstration purposes, including all data, analyses, and conclusions. This project is covered under the [MIT License](LICENSE), allowing for reuse with proper attribution.

[requirements.txt](requirements.txt): This file lists all the Python libraries and dependencies required to run the project. Install them using `pip install -r requirements.txt`.

[Ville Nurminen's LinkedIn Profile](https://www.linkedin.com/in/villenurminen/)

## Summary of libraries used:
| Tool/Library | Description | Homepage |
|--------------|-------------|----------|
| <div align="center"><img src="htmlsupport/NumPy.svg" alt="NumPy Logo" height="60"></div> | NumPy: A library for numerical computations in Python, supporting arrays and matrices. | [NumPy Homepage](https://numpy.org/) |
| <div align="center"><img src="htmlsupport/python.svg" alt="Python Logo" height="60"></div> | Python: The programming language used for this project. | [Python Homepage](https://www.python.org/) |
| <div align="center"><img src="htmlsupport/seaborn.svg" alt="Seaborn Logo" height="60"></div> | Seaborn: A Python visualization library based on Matplotlib. | [Seaborn Homepage](https://seaborn.pydata.org/) |
| <div align="center"><img src="htmlsupport/scikit.svg" alt="Scikit Logo" height="60"></div> | Scikit-learn: A machine learning library for Python. | [Scikit-learn Homepage](https://scikit-learn.org/) |
| <div align="center"><img src="htmlsupport/pandas.svg" alt="Pandas Logo" height="60"></div> | Pandas: A data manipulation and analysis library for Python. | [Pandas Homepage](https://pandas.pydata.org/) |
| <div align="center"><img src="htmlsupport/Jupyter.svg" alt="Jupyter Logo" height="60"></div> | Jupyter Notebook: An interactive environment for running Python code. | [Jupyter Homepage](https://jupyter.org/) |
|              | Python Datamule: A library for efficient data extraction and transformation from SEC EDGAR. | [Python Datamule Homepage](https://github.com/your-datamule-link) |
|              | SP500 Market Data Downloader: A tool for retrieving historical and real-time market data for the S&P 500 index. | [SP500 Market Data Downloader Homepage](https://github.com/your-sp500-link) |
| <div align="center"><img src="htmlsupport/simfin.png" alt="SimFin Logo" height="60"></div> | SimFin: A platform for accessing financial data and analytics. | [SimFin Homepage](https://www.simfin.com/en/) |

# Define the Objective

This section outlines the various analytical methods employed in the project. These include statistical techniques and machine learning models, which are applied to derive insights from financial data, specifically focusing on financial statement analyzes. For more information on the academic foundation of these methods, visit the [Ben Graham Centre for Value Investing](https://www.ivey.uwo.ca/bengrahaminvesting/). Academic references are further quoted when relevant in their respective sections. 

The scope of this excersice covers S&P500 data.

Key formulas and functions

# Collect Data



## Diagram of data and tools used in this project:

```mermaid
---
config:
  layout: fixed
---
flowchart TB
    A{{"GitHub repository"}} <--> n8["Jupyter Notebook(s) for data analyses"] & nl["Pandas Dataframe"]
    nl <--> n9["Python Datamule API"]
    nl --> n10["SP500 Data loader API"]
    n9 --> n12["The Securities and Exchange Commission (EDGAR)"]
    n10 --> n13["Yahoo Finance"]
    n8 --> n14["Seaborn"] & n15["Internally generated functions"] & n16["scikit-learn"]
    A --> n17["Instructions (this document)"]
    n8@{ shape: proc}
    nl@{ shape: disk}
    n9@{ shape: subproc}
    n10@{ shape: subproc}
    n12@{ shape: db}
    n13@{ shape: db}
    n17@{ shape: doc}
    style A stroke:#000000,fill:transparent
    style n8 stroke:#000000,fill:transparent
    style nl stroke:#000000,fill:transparent
    style n9 stroke:#000000,fill:transparent
    style n10 stroke:#000000,fill:transparent
    style n12 stroke:#000000,fill:transparent
    style n13 stroke:#000000,fill:transparent
    style n14 stroke:#000000,fill:transparent
    style n15 stroke:#000000,fill:transparent
    style n16 stroke:#000000,fill:transparent
    style n17 stroke:#000000,fill:transparent
```



## Dataframe structure and key variables
Tähän kuvaus donwloadatuista tauloista ja miten löytyy esim tase loppusumma jne

# Descriping the data
kuvaajia ja sen semmoista esim industry classification

# Analysing the data
tähän kova ydin

## Formulas and functions

määritellään ensin akateemiseen taustaan viitaten funktiot ja muu laskenta

## Machine learning models and predictions

# Conclusions and further development ideas