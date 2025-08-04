import pandas as pd
from utils import generate_report

def main():
    print("=== ChemLab AutoReport ===")
    file_path = input("Enter path to your lab dataset (CSV): ")
    try:
        data = pd.read_csv(file_path)
        print(f"Data loaded successfully. {len(data)} rows found.")
        generate_report(data)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
