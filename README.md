# api-data-fetcher
Python-based CLI application that fetches data from a public API, cleans and normalizes the response, and exports structured data into CSV format with logging and debugging support.
## Task 2: API Data Fetcher (Public API → CSV)

### Objective

To fetch data from a public API, process and clean the retrieved data, and store the structured output into a CSV file using Python.

### Description

In this task, a Python-based API Data Fetcher application was developed to collect data from a public API endpoint. The application sends HTTP requests to the API, validates responses, extracts required fields, cleans and normalizes the data, and finally stores the processed data into a CSV file. Additionally, the raw API response is saved for debugging and verification purposes.

### Tasks Performed

* Selected a public API endpoint
* Sent API request with timeout and status validation
* Parsed JSON response data
* Extracted required fields from API response
* Implemented data normalization and cleaning
* Handled missing or null values
* Converted data types appropriately
* Transformed API data into CSV-compatible rows
* Generated CSV file with headers
* Saved raw API response as JSON for debugging
* Added logging for execution details such as fetch time and record count

### Tools Used

* Python
* Requests Library
* CSV Module
* JSON Handling
* Logging Module
* VS Code

### Output Files

* **output.csv** – Cleaned and structured dataset
* **raw_response.json** – Original API response for debugging
* **log.txt** – Execution logs including fetch time and record count

### Result

The API Data Fetcher successfully retrieves data from the public API, processes and normalizes the information, and stores the cleaned dataset into a CSV file. The application ensures reliable data fetching with proper error handling and logging support.

