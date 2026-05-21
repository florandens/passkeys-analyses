import json
import random

INPUT_FILE = "Result_Detection/oauth_urls.json"
OUTPUT_FILE = "ValidationSet_oauth.json"
SAMPLE_SIZE = 100


def main():
    random.seed(42)
    # Load input JSON
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    domains = data.get("domains", [])

    if not isinstance(domains, list):
        raise ValueError("Invalid format: 'domains' must be a list")

    # Ensure we don't exceed available domains
    sample_size = min(SAMPLE_SIZE, len(domains))

    # Random unique selection
    selected = random.sample(domains, sample_size)

    # Prepare output structure
    output_data = {
        "count": sample_size,
        "domains": selected
    }

    # Write output JSON
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2)

if __name__ == "__main__":
    main()