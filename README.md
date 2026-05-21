# MongoDB Python Utilities

This project provides Python helper functions to retrieve and process data from a MongoDB database.

## Configuration

Create a `config.py` file in the root of the project with the following variables:

```python
MONGO_URI = "your_mongo_uri"
DATABASE = "your_database_name"
COLLECTION = "your_collection_name"
```

## Files

* `basic_database_function.py`
  Contains generic functions that can be used with any MongoDB database.

* `specific_database_function.py`
  Contains functions tailored to a specific database structure.

## Usage

Import the required functions in your script:

```python
from basic_database_function import your_function
```

or

```python
from specific_database_function import your_function
```

Then call the function with the appropriate parameters.

## Analyse of API
The selectLibaresVersion go over the api calles that are made and search to typically libaries that used and search for version numbers, first only in the url and if there is no hit it load the JavaScript code and search there for version numbers

## Random Selection
This is file that you take a input file and select the 100 domains out of the list

## Rankdomains 
Take the tranko list to map the domain from a list to map that on the 100K to give it a rank in a domain.

## Notes

* Make sure your MongoDB instance is running and accessible via `MONGO_URI`.
* The structure of your documents may affect how the functions behave, especially in `specific_database_function.py`.
