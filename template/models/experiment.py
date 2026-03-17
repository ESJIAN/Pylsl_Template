from dataclasses import dataclass


@dataclass
class ExperimentRecord:
    name: str
    subject_id: str
    sampling_rate: float
