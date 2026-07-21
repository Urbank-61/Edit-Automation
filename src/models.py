from dataclasses import dataclass
from pathlib import Path

@dataclass
class IngestSessions:
    project_name_: str
    source: Path
    destination: Path
    