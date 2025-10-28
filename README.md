
# AI Sheet Agent

This project is an AI agent that can interact with Google Sheets and Excel files using natural language commands.

## Core Features

- **Natural Language Understanding (NLU):** The agent can understand commands like:
    - "Read the data from `my_sheet.xlsx`"
    - "What is the total sales in the 'Sales' sheet?"
    - "Find all rows where the 'Country' is 'USA'"
    - "Add a new row with the following data: ..."
- **Spreadsheet Interaction:** The agent can perform actions on spreadsheets, such as:
    - Reading data from cells, rows, and columns.
    - Writing data to cells.
    - Searching for data.
    - Performing calculations (e.g., sum, average).
- **Conversational Interface:** The agent has a simple command-line interface (CLI) where users can type their commands and see the results.

## Proposed Architecture

- **CLI (Command-Line Interface):** The main entry point for the user to interact with the agent.
- **NLU Engine:** Parses the user's natural language commands and extracts the intent and entities.
- **Spreadsheet Manager:** Handles the actual interaction with the spreadsheet files.
- **Response Generator:** Takes the results from the Spreadsheet Manager and generates a user-friendly response.

## Technology Stack

- **Programming Language:** Python
- **CLI:** Python's built-in `input()` and `print()` functions.
- **NLU:** Start with a simple keyword-based approach and then move to a more sophisticated solution using libraries like `spaCy` or a cloud-based NLU service.
- **Excel Interaction:** `pandas` and `openpyxl`.
- **Google Sheets Interaction:** `google-api-python-client` and `google-auth-oauthlib`.

## Development Plan

1.  **Phase 1: Basic Excel Interaction (CLI)**
    - Create a simple CLI that can take a file path as input.
    - Implement the functionality to read and display the data from an Excel file.
    - No NLU in this phase. The user will provide direct commands like `read <file_path>`.
2.  **Phase 2: Basic NLU**
    - Introduce a simple NLU engine to parse commands like "read `my_sheet.xlsx`".
    - The agent will identify the intent (read) and the file name.
3.  **Phase 3: Advanced Excel Interaction**
    - Implement more advanced features like searching, filtering, and writing data to Excel files.
4.  **Phase 4: Google Sheets Integration**
    - Add a module to the Spreadsheet Manager to handle Google Sheets.
    - This will involve setting up Google API credentials and using the Google Sheets API.

## Usage

### `add-column`

Adds a new column to an Excel sheet.

```
python main.py add-column <file_path> --sheet_name <sheet_name> --column_name <column_name> --default_value <default_value>
```

### `add-row`

Adds a new row to an Excel sheet.

```
python main.py add-row <file_path> --sheet_name <sheet_name> <value1> <value2> ...
```
