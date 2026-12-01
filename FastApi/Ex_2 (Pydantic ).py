from pydantic import BaseModel,ValidationError,Field

class ExperintRun(BaseModel):
    experiment_name: str
    parent_run_id: str | None
    learning_rate: float
    run_id: UUID
    metrix: dict[str, float]