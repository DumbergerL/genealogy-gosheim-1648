# Analysis of Gosheim Marriage Records (Post-1648)

This repository investigates the impact of European migration on the reconstruction of Gosheim following the Thirty Years' War.

## Objective & Method

By analyzing historical parish marriage register entries recorded after 1648, this project seeks to quantify and trace the origins of individuals settling in Gosheim during the post-war recovery period.

## Analysis Pipeline

1. **Transcription:** Use [Kraken OCR](https://kraken.re/) to automatically transcribe handwritten text from raw scans of the parish registers.
2. **Information Extraction:** Apply a Large Language Model (LLM) to parse the transcribed text and extract structured information—specifically focusing on the place of origin of the spouses.
3. **Validation:** Verify and clean the structured data extracted by the LLM against the original sources to ensure accuracy.
4. **Analysis & Insights:** Generate demographic insights and visualizations regarding migration patterns and their role in rebuilding the community.

## Data Structure

The data pipeline organizes files sequentially by processing stage:

```text
data/
├── church-records/
│   └── gosheim_1-01_pg0001.jpg   # Original scanned image of the parish register
├── transcription/
│   └── gosheim_1-01_pg0001.txt   # Kraken OCR transcription of the handwriting
└── llm-analysis/
    └── gosheim_1-01_pg0001.json  # Structured extraction results from the LLM
```