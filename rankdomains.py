import pandas as pd
import tldextract
import json

def read_json_file(file_path, encoding="utf-8"):
    with open(file_path, "r", encoding=encoding) as f:
        return json.load(f)


def write_json_file(data, file_path):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def count_domain_ranks(data, df):
    countLessThan1000 = 0
    countLessThan10000 = 0
    countLessThan100000 = 0
    countLessThan5000 = 0
    passkey_urls = data["domains"]

    df_sites = df.copy()
    df_sites['site_norm'] = df_sites['site'].astype(str).str.strip().str.lower()
    tranco_map = df_sites.set_index('site_norm')['number'].to_dict()

    for url in passkey_urls:
        registered_domain = tldextract.extract(url).registered_domain
        if not registered_domain:
            print(f"Couldn't extract registered domain from '{url}'")
            continue
        registered_domain = registered_domain.strip().lower()

        # Guarded lookup to avoid IndexError when there is no match
        result = tranco_map.get(registered_domain)
        if result is None:
            print(f"Domain {registered_domain} not found in Tranco list")
            continue
        try:
            result = int(result)
        except Exception:
            pass

        if result < 1000:
            countLessThan1000 += 1
        elif result < 5000:
            countLessThan5000 += 1
        elif result < 10000:
            countLessThan10000 += 1
        elif result <= 100000:
            countLessThan100000 += 1
        else:
            print(f"Domain {registered_domain} has rank {result} which is greater than 100000")
    counts = {
        "less_than_1000": countLessThan1000,
        "less_than_5000": countLessThan5000,
        "less_than_10000": countLessThan10000,
        "less_than_100000": countLessThan100000
    }
    return counts

def compare_json_data(oauth_json, passkeys_json):
    set_oauth = set(oauth_json.get('domains', []))
    set_passkeys = set(passkeys_json.get('domains', []))
    
    overlap = sorted(list(set_oauth.intersection(set_passkeys)))
    only_oauth = sorted(list(set_oauth.difference(set_passkeys)))
    only_passkeys = sorted(list(set_passkeys.difference(set_oauth)))

    overlap_result = {"count": len(overlap),"data": overlap}

    only_oauth_result = {
        "count": len(only_oauth),
        "data": only_oauth
    }

    only_passkeys_result = {
        "count": len(only_passkeys),
        "data": only_passkeys
    }
    write_json_file(overlap_result, 'oauth_and_passkeys.json')
    write_json_file(only_oauth_result, 'only_oauth.json')
    write_json_file(only_passkeys_result, 'only_passkeys.json')
    print(f"loginpage suport passkeys or oauth: {len(only_oauth)+len(only_passkeys) + len(overlap)}")

def main():
    tranco = pd.read_csv('tranco_ZWZ5G.csv', names=['number', 'site'])

    #passkeys
    passkeys = read_json_file("Result_Detection/passkey_urls.json")
    passkey_counts = count_domain_ranks(passkeys, tranco)
    write_json_file(passkey_counts, "ranks_of_urls/passkey_domain_ranks.json")
    
    #oauth
    oauth = read_json_file("Result_Detection/oauth_urls.json")
    oauth_counts = count_domain_ranks(oauth, tranco)
    write_json_file(oauth_counts, "oauth_domain_ranks.json")
    
    compare_json_data(oauth, passkeys)

if __name__ == "__main__":
    main()
