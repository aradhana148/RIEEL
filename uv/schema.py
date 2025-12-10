from enum import Enum
from typing import List, Optional, Union
from pydantic import BaseModel, Field

# Enums for Status Types as described in the paper
class UncertaintyLevel(str, Enum):
    UNCERTAIN = "Uncertain"
    SUPPOSED = "Supposed"
    CERTAIN = "Certain" # Default if not specified

class SeverityLevel(str, Enum):
    MILD = "Mild"
    MODERATE = "Moderate"
    SEVERE = "Severe"

class ProgressType(str, Enum):
    APPEAR = "Appear"
    IMPROVE = "Improve"
    MAINTAIN = "Maintain"
    WORSEN = "Worsen"
    DISAPPEAR = "Disappear"

# Entity Types
class Anatomy(BaseModel):
    name: str = Field(..., description="The anatomical location name")
    id: str = Field(..., description="Unique identifier for the anatomy entity in the report")

class Observation(BaseModel):
    name: str = Field(..., description="The observation description (e.g., 'nodules', 'no abnormalities')")
    is_abnormal: bool = Field(..., description="True if it's an abnormal observation, False if normal")
    id: str = Field(..., description="Unique identifier for the observation entity")
    
    # Status attributes
    uncertainty: Optional[UncertaintyLevel] = Field(None, description="Uncertainty level")
    severity: Optional[SeverityLevel] = Field(None, description="Severity level")
    progress: Optional[ProgressType] = Field(None, description="Progress status")
    local_prominence: Optional[str] = Field(None, description="Local prominence description if applicable")

# Relation
class RelationType(str, Enum):
    LOCATED_AT = "Located at"
    MODIFY = "Modify" # Typically for status modifying observation, but here status is embedded in Observation model for simplicity, or we can use this for separate nodes.
                      # The paper mentions "edge between status node and observation node".
                      # For a simpler JSON output, we might nest status in observation, but let's stick closer to a graph structure if we want strict adherence,
                      # however, for practical extraction, nested is often easier. 
                      # Let's support an explicit relation structure to map Observation -> Anatomy.

class Relation(BaseModel):
    source_id: str = Field(..., description="ID of the source entity (e.g., Observation)")
    target_id: str = Field(..., description="ID of the target entity (e.g., Anatomy)")
    type: RelationType = Field(..., description="Type of the relationship")

# Full Report Extraction
class ExtractionResult(BaseModel):
    observations: List[Observation] = Field(default_factory=list)
    anatomical_locations: List[Anatomy] = Field(default_factory=list)
    relations: List[Relation] = Field(default_factory=list)
