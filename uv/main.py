from uv.extractor import RIEEL
import json

def main():
    # Sample radiology report text (simulated)
    report_text = """
    Patient: John Doe
    Date: 2023-10-27
    Findings:
    Bilateral chest structures are symmetrical. 
    Nodules are seen in the right upper lung, appearing severe and worsening since last exam.
    Left lung pleural effusion is noted, which is supposed.
    Heart size is normal with no abnormalities.
    """

    print("--- 1. Initializing RIEEL System ---")
    reeel_system = RIEEL()

    print("\n--- 2. Processing Report ---")
    print(f"Input Report:\n{report_text.strip()}")
    
    result = reeel_system.extract(report_text)

    print("\n--- 3. Extracted Information (JSON) ---")
    # Convert Pydantic model to JSON
    print(result.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
