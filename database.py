from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure
import config as cfg
import basic_database_function as basic_db
import specific_database_function as specific_db
import json
import globals

API_KEYWORD_LIST = ["webauthn-rs", "simplewebauthn", "yubico", "webauthn"] #https://passkeys.dev/docs/tools-libraries/libraries/

#setup connection to MongoDB
def get_collection(uri=cfg.MONGO_URI, db_name=cfg.DATABASE, col_name=cfg.COLLECTION):
    """Return a MongoDB collection object."""
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    return client[db_name][col_name]
  

 
"""
Made by AI
Questions to ask the AI:
Write a function that can print the result of the functions in atable format comming from
count_by_field_value function and count_documents function
"""
def print_table(data, title="Result"):                      
    """
    Pretty-print any result returned by the functions below.
 
    Accepts:
        int        -> single count value
        dict       -> key/value table
        list[dict] -> table of documents
        list[str]  -> simple list
    """
    print(f"\n{'─' * 44}")
    print(f"  {title}")
    print(f"{'─' * 44}")
 
    if isinstance(data, int):
        print(f"  Count : {data}")
 
    elif isinstance(data, dict):
        for key, val in data.items():
            print(f"  {key:<12}: {val}")
 
    elif isinstance(data, list):
        if not data:
            print("  (no results)")
        elif isinstance(data[0], dict):
            for i, doc in enumerate(data, 1):
                print(f"\n  [{i}]")
                for key, val in doc.items():
                    print(f"    {key}: {val}")
        else:
            for item in data:
                print(f"  • {item}")
 
    else:
        print(f"  {data}")
 
    print(f"{'─' * 44}\n")

def write_data_to_file(data, output_path):
    """Write dict/list/scalar data to a file and return written item count."""
    with open(output_path, "w", encoding="utf-8") as f:
        if isinstance(data, dict):
            f.write(json.dumps(data, ensure_ascii=False, indent=2, default=str))
            item_count = len(data)
        elif isinstance(data, list) and data:
            for item in data:
                f.write(json.dumps(item, ensure_ascii=False, default=str) + "\n")
            item_count = len(data)
        elif isinstance(data, list):
            item_count = 0
        else:
            f.write(str(data))
            item_count = 1

    return item_count

def main():
    try:
        col = get_collection()
        print("Connected to MongoDB")
    except ConnectionFailure as e:
        print(f"x Could not connect: {e}")
        return
    
    """the database count function to every site or subsite in the dataset"""
    print_table(basic_db.count_documents(col), "Total documents in collection")

    """count in the database every diffrent website it visit, it remove the one that comming form the login generator"""
    count_website = basic_db.count_by_field_value(col, "command.origin", "UrlGenerator")
    print(f"Count of documents every document from UrlGenerator: {count_website}")
    count_website = basic_db.count_by_field_value(col, "command.origin", "UrlGenerator", {"result.scripts.SearchPasskeys.data.website_exists": True})
    print(f"Count of documents with from UrlGenerator and the website exists: {count_website}")

    count_website = basic_db.count_by_field_value(col, "command.origin", "LoginGenerator")
    print(f"Count of documents with LoginGenerator: {count_website}")
    count_website = basic_db.count_by_field_value(col, "command.origin", "LoginGenerator", {"result.scripts.SearchPasskeys.data.website_exists": True})
    print(f"Count of document from LoginGenerator and website exists: {count_website}")

    count_unique_websites = basic_db.get_unique_login_pages(col)
    print(f"Count of unique login pages: {count_unique_websites}")

    count_website = basic_db.count_by_field_value(col, "result.scripts.SearchPasskeys.data.website_exists", True, {"result.scripts.SearchPasskeys.data.login_page": True})
    print(f"Count of documents with website exists and login page: {count_website}")


    """Find API calls with specified keywords and store results to file"""
    api = specific_db.search_api_calls(col, API_KEYWORD_LIST)
    write_data_to_file(api, "api_calls_with_keywords.json")

    """the html keywords scanner for passkeys and oauth"""
    results = specific_db.scan_html_keywords(col, globals.PASSKEY_ARRAY_LIST, globals.OAUTH_ARRAY_LIST)
    write_data_to_file(results["passkey"], "Result_Detection/passkey_urls.json")
    write_data_to_file(results["oauth"], "Result_Detection/oauth_urls.json")

if __name__ == "__main__":
    main()