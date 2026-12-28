# Analysis of Gosheim Marriage Records (Post-1648)

This repository investigates the impact of European migration on the reconstruction of Gosheim following the Thirty Years' War.

## Objective & Method

By analyzing historical parish marriage register entries recorded after 1648, this project seeks to quantify and trace the origins of individuals settling in Gosheim during the post-war recovery period.

## Analysis Pipeline

1. **Transcription:** Use [Kraken OCR](https://kraken.re/) to automatically transcribe handwritten text from raw scans of the parish registers.
2. **Information Extraction:** Apply a Large Language Model (LLM) to parse the transcribed text and extract structured information—specifically focusing on the place of origin of the spouses.
3. **Validation:** Verify and clean the structured data extracted by the LLM against the original sources to ensure accuracy.
4. **Analysis & Insights:** Generate demographic insights and visualizations regarding migration patterns and their role in rebuilding the community.

## Running the Gemini extraction

Install the Python dependency with `python -m pip install -r requirements.txt`.
Set `GOOGLE_API_KEY` in the ignored `config.ini`, and set `START_PAGE` and
`END_PAGE` to page basenames such as `gosheim_1-01_pg0016`. Both endpoints are
included. The optional `MODEL` setting defaults to `gemini-pro-latest` and can
be changed to another model available to your AI Studio API key.

Run the extractor from the repository root:

```shell
python src/extract_marriages.py
```

For each page in the configured range, the script sends its scan and matching
transcription to Google AI Studio and writes a JSON array to
`data/llm-analysis` using the page's basename. The output contains English
field names; dates are normalized to ISO format only when unambiguous, and
origins use modern place-name spellings when identifiable. Unclear values are
`null`. Review the generated data against the original records before using it.

On Windows, the script verifies TLS certificates using the Windows trusted
certificate store. If your network uses a TLS-inspecting proxy, its CA
certificate must be trusted by Windows. Alternatively, set the optional
`GOOGLE_CA_BUNDLE` setting in `config.ini` to the path of a PEM CA bundle
(relative paths are resolved relative to `config.ini`). Certificate
verification remains enabled.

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

## Resulsts

Results of the llm can be combined in one csv with the script `src/collect-llm-analyis.py`. The raw llm results are also stored in [`data/results/raw_llm_analyis.csv`](data/results/raw_llm_analyis.csv). 

I then crosschecked every record and corrected the origins in the file [`data/results/evaluated_results.xlsx`](data/results/evaluated_results.xlsx). I also added some statistics.
