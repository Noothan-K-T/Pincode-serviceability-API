# Pincode Serviceability API – Submission

## 1. How to run

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

Open the following URL in your browser to test the API:

http://127.0.0.1:5000/serviceability?pincode=560034&cod_amount=1200

The API returns JSON containing the pincode, city, serviceability status, COD eligibility, and reason.

## 2. My first prompt

**Tool used:** ChatGPT

**Prompt:**

"Build a small HTTP API using Python Flask that checks delivery serviceability based on a pincode and COD amount. Load the pincode information from the provided CSV file. The API should accept pincode and cod_amount as query parameters and return JSON indicating whether the pincode is serviceable, whether COD is allowed, and the reason if it is not allowed. Handle invalid inputs, missing pincodes, duplicate records, and missing COD limits."

## 3. Assumptions I made

1. The duplicate pincode 411001 has conflicting COD information. I decided to return HTTP 409 Conflict instead of arbitrarily selecting one record.
2. For pincode 411045, the maximum COD amount is missing. I decided to deny COD because the limit cannot be verified.
3. If a pincode is marked as unserviceable, delivery is unavailable regardless of its COD flag.
4. COD is allowed when the requested amount is equal to the maximum COD limit.
5. If a pincode does not exist in the CSV file, the API returns HTTP 404.
6. Invalid pincodes and negative or non-numeric COD amounts return HTTP 400.

## 4. One thing the AI got wrong and how I caught it

The initial implementation could treat pincode values as numbers. This could cause problems because pincodes are identifiers and should be handled as strings.

I checked the CSV loading logic and corrected it by using `dtype={"pincode": str}` in Pandas.

## 5. One bug I hit and how I fixed it

The application initially could not locate the CSV file when running from a different working directory.

I fixed this by using Python's `Path(__file__).resolve().parent` to locate the CSV file relative to the application file.

## 6. What I would do with more time

- Add automated unit tests for valid and invalid requests.
- Improve error handling and API documentation.
- Add logging to record API requests and errors.
- Optimize CSV lookup for larger datasets.
- Deploy the API to a cloud platform.