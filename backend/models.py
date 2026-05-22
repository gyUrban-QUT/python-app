"""
models.py
Defines the Job hierarchy (parent + child classes).
Polymorphism: each subclass implements its own execute().
"""
class Job:
    """Parent/base class shared by all job types."""
    # attributes
    def __init__(self, job_id: int, description: str) -> None:
        self.job_id = job_id
        self.description = description
        self.status = "pending"
    
    # methods
    def execute(self) -> None:
        """Must be overridden by subclasses"""
        raise NotImplementedError("Each job must implement its own execution logic.")

    def mark_done(self) -> None:
        self.status = "completed"

    def __repr__(self) -> str:
        # what is this? TBC
        return f"<Job id={self.job_id} status={self.status}desc='{self.description}'>"
    

class EmailJob(Job):
    """Child class: sends an email."""
    def __init__(self, job_id: int, recipient:str) -> None:
        # super() calls the parent constructor
        super().__init__(job_id, f'Send email to {recipient}')
        self.recipient = recipient

    def execute(self) -> None:
        print(f"Sending email to {self.recipient}...")
        self.mark_done()

class DataProcessingJob(Job):
    """Child class: processes a dataset."""
    def __init__(self, job_id: int, dataset:str) -> None:
        # super() calls the parent constructor
        super().__init__(job_id, f'Process dataset {dataset}')
        self.dataset = dataset

    def execute(self) -> None:
        print(f"Processing dataset {self.dataset}...")
        self.mark_done()