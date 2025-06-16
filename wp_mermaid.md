```<mermaid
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

```mermaid
flowchart TD
  A["sinfindata/"] --> B["companies.csv"]
  A --> C["financials.csv"]
  A --> D["prices.csv"]
  A --> E["sectors.csv"]
  style A stroke:#000000,fill:transparent
  style B stroke:#000000,fill:transparent
  style C stroke:#000000,fill:transparent
  style D stroke:#000000,fill:transparent
  style E stroke:#000000,fill:transparent
```