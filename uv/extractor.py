import json
from .schema import ExtractionResult, Observation, Anatomy, Relation, UncertaintyLevel, SeverityLevel, RelationType
from .prompt_builder import PromptBuilder

class RIEEL:
    def __init__(self):
        self.prompt_builder = PromptBuilder()

    def _mock_llm_call(self, prompt: str) -> str:
        """
        Simulates an LLM response. In a real scenario, this would call an API (e.g., OpenAI, custom model).
        """
        # Return a mock JSON string based on a common chest X-ray example
        mock_response = {
            "observations": [
                {
                    "id": "obs_1",
                    "name": "nodules",
                    "is_abnormal": True,
                    "severity": "Severe",
                    "progress": "Worsen"
                },
                {
                    "id": "obs_2",
                    "name": "pleural effusion",
                    "is_abnormal": True,
                    "uncertainty": "Supposed"
                },
                {
                    "id": "obs_3",
                    "name": "no abnormalities",
                    "is_abnormal": False
                }
            ],
            "anatomical_locations": [
                {
                    "id": "anat_1",
                    "name": "right upper lung"
                },
                {
                    "id": "anat_2",
                    "name": "left lung"
                },
                 {
                    "id": "anat_3",
                    "name": "heart"
                }

            ],
            "relations": [
                {
                    "source_id": "obs_1",
                    "target_id": "anat_1",
                    "type": "Located at"
                },
                 {
                    "source_id": "obs_2",
                    "target_id": "anat_2",
                    "type": "Located at"
                },
                 {
                    "source_id": "obs_3",
                    "target_id": "anat_3",
                    "type": "Located at"
                }
            ]
        }
        return json.dumps(mock_response)

    def extract(self, report_text: str) -> ExtractionResult:
        """
        Main method to extract information from the report.
        """
        # 1. Build Prompt (In a real scenario, we'd send this to the LLM)
        user_prompt = self.prompt_builder.construct_prompt(report_text)
        system_prompt = self.prompt_builder.get_system_prompt()
        
        # 2. Get LLM Response (Mocked)
        # We pass the report text to the mock just in case we want to add simple logic later, 
        # but right now it returns static data.
        raw_response = self._mock_llm_call(user_prompt)

        # 3. Parse Output
        try:
            data = json.loads(raw_response)
            result = ExtractionResult(**data)
            return result
        except json.JSONDecodeError:
            print("Error decoding JSON from LLM")
            return ExtractionResult()
        except Exception as e:
            print(f"Error parsing validation: {e}")
            return ExtractionResult()
