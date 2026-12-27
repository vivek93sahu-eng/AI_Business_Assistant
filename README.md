# AI Business Assistant

AI Business Assistant is a Streamlit application that combines Google's Gemini model with uploaded business documents. Users can ask questions, upload multiple PDF, Excel, or CSV files, and receive answers grounded in the extracted file content.

## Features

- AI-generated answers using Google Gemini
- PDF text extraction
- Excel workbook and sheet extraction
- CSV data extraction
- Support for multiple uploaded files
- Context-aware prompts that use uploaded document content
- Clear warnings when required input is missing
- Graceful display of application errors

## Supported File Types

| File type | Extension |
| --- | --- |
| PDF | `.pdf` |
| Excel | `.xlsx`, `.xls` |
| CSV | `.csv` |

## Technology Stack

- Python
- Streamlit
- Google Gen AI SDK
- Pandas
- PyPDF
- python-dotenv
- OpenPyXL
- xlrd

## Project Structure

```text
AI_Business_Assistance/
|-- app.py
|-- ai_engine.py
|-- config.py
|-- requirements.txt
|-- README.md
|-- .env
`-- .venv/
```

## Prerequisites

- Python 3.10 or newer
- A Google Gemini API key
- Internet access

## Installation

1. Open a terminal in the project folder.

2. Create a virtual environment:

```powershell
python -m venv .venv
```

3. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

5. Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

For an existing virtual environment, the app can also read the key from `.venv/.env`.

Keep API keys private and do not commit `.env` files to source control.

### Streamlit Community Cloud

In the Streamlit Cloud app, open **Manage app → Settings → Secrets** and add:

```toml
GEMINI_API_KEY = "your_gemini_api_key_here"
```

Then reboot or redeploy the app.

## Run the Application

```powershell
python -m streamlit run app.py
```

Open:

```text
http://localhost:8501
```

## How to Use

1. Upload one or more PDF, Excel, or CSV files, if needed.
2. Enter a business question in the text area.
3. Select **Generate Answer**.
4. Review the attached-file names and AI response displayed by the app.

Example prompts:

- Analyse the uploaded sales report and identify the top-performing products.
- Summarise key risks from the uploaded PDF.
- Create a marketing plan based on this business data.
- Compare revenue across all sheets in the uploaded workbook.

## Configuration

The Gemini API key is loaded by [config.py](config.py) from one of these locations:

1. The environment variable `GEMINI_API_KEY`
2. A project-root `.env` file
3. `.venv/.env`

The Gemini request is handled in [ai_engine.py](ai_engine.py) using the `gemini-3.5-flash-lite` model.

## Troubleshooting

### API key not found

Ensure `GEMINI_API_KEY` is defined in a project `.env` file or as an environment variable. Restart Streamlit after changing it.

### Module not found

Activate the virtual environment and reinstall dependencies:

```powershell
python -m pip install -r requirements.txt
```

### Port 8501 is unavailable

Stop the existing Streamlit process or run the app on another port:

```powershell
python -m streamlit run app.py --server.port 8502
```
