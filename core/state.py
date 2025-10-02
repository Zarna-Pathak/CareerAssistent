from typing import TypedDict, Optional, Any

class AgentState(TypedDict):
    user_query: str
    job_description: str
    resume_file: object  # Uploaded file
    result: Optional[str]
    next: Optional[str]
