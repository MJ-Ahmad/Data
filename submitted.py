import json
import os

FILE_PATH = "submitted.json"

def load_existing():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def save_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def main():
    new_entry = {
        "name": "Demo User",
        "email": "demo@example.com",
        "phone": "0123456789",
        "comment": "Test submission",
        "timestamp": "2026-04-28T22:00:00"
    }

    data = load_existing()
    if len(data) >= 150:
        print("Limit reached: 150 entries only.")
        return

    data.append(new_entry)
    save_data(data)

    print(f"Total entries: {len(data)}")
    print("submitted.json updated successfully.")

if __name__ == "__main__":
    main()
