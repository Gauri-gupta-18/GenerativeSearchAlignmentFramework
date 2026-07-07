# Generative Search Alignment Framework (GSAF)

This framework is an SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) relevance and ranking engine. It dynamically loads plugins to evaluate websites across multiple technical and content quality dimensions.

## Architecture

The system uses a modular plugin architecture based around `controller.py` (FastAPI backend) and `main.py` (CLI entry point).
- **Plugins (`plugins/`)**: Modules are automatically loaded based on folder structure. All technical schema checkers run in the `technical_foundations` cluster.
- **SiteData (`models/site_data.py`)**: Responsible for downloading, parsing, and caching website content (HTML, Soup, JSON-LD) *once* per request, passing the structured data down to all plugins to eliminate duplicate network requests.
- **Helpers (`utils/helpers.py`)**: Utilities for fetching third-party metrics like Open PageRank and building `SiteData`.

## Folder Structure

```
├── main.py                  # CLI entry point
├── controller.py            # FastAPI backend entry point
├── requirements.txt         # Python dependencies
├── .env.example             # Template for API keys
├── utils/                   # Shared utilities (e.g., helpers.py)
├── models/                  # Pydantic models and data structures
└── plugins/                 # SEO evaluation plugins
    └── technical_foundations/
        ├── article_schema/
        ├── faq_schema/
        └── ...
```

## Installation

This repository is fully portable and can be cloned and run immediately by any developer.

1. Clone the repository:
   ```bash
   git clone <repo_url>
   cd pageranking-test
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   *Edit `.env` to add your Open PageRank API key.*

## Running the Project

### Command Line Interface (CLI)
To run the analyzer from the terminal:
```bash
python main.py
```
You will be prompted to enter a URL and an optional target keyword.

### API Server
To run the FastAPI server:
```bash
uvicorn controller:app --reload
```
You can then submit POST requests to `http://127.0.0.1:8000/analyze` with a JSON payload:
```json
{
  "url": "https://example.com",
  "keyword": "seo tools"
}
```

## Plugin System Explanation

Plugins evaluate specific SEO factors. To add a new module:
1. Create a folder inside the appropriate cluster (e.g., `plugins/technical_foundations/my_new_metric/`).
2. Create a file named `main_metric_XX.py`.
3. Implement a `run(site_data)` function that returns a standardized dictionary:
```python
def run(site_data):
    return {
        "factor": "Metric Name",
        "score": 100,
        "status": "Success",
        "details": {},
        "recommendations": []
    }
```
The framework automatically discovers, loads, and executes your plugin on the next run.
