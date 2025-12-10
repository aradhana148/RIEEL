import json
from .schema import ExtractionResult

class PromptBuilder:
    def __init__(self):
        self.system_prompt = """You are an expert radiologist and medical coder. Your task is to extract structured clinical information from radiology reports. 
You must identify:
1. Abnormal Observations: Any pathological findings or diagnoses.
2. Normal Observations: Statements indicating the absence of abnormalities (e.g., "no pleural effusion").
3. Anatomical Locations: The body parts associated with each observation.
4. Status: Extra details for observations including:
    - Uncertainty (Uncertain, Supposed)
    - Severity (Mild, Moderate, Severe)
    - Progress (Appear, Improve, Maintain, Worsen, Disappear)
    - Local Prominence

5. Relations: Link each Observation to its Anatomical Location using "Located at".

Output the result as a valid JSON object matching the following structure:
{
  "observations": [
    {
      "id": "obs_1",
      "name": "...",
      "is_abnormal": true/false,
      "uncertainty": "...",
      "severity": "...",
      "progress": "...",
      "local_prominence": "..."
    }
  ],
  "anatomical_locations": [
    {
      "id": "anat_1",
      "name": "..."
    }
  ],
  "relations": [
    {
      "source_id": "obs_1",
      "target_id": "anat_1",
      "type": "Located at"
    }
  ]
}
"""

    def construct_prompt(self, report_text: str) -> str:
        user_prompt = f"""
Please extract information from the following radiology report:

---
{report_text}
---

Return ONLY the JSON object.
"""
        return user_prompt

    def get_system_prompt(self) -> str:
        return self.system_prompt
