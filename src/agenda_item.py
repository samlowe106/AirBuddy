from dataclasses import dataclass


@dataclass
class AgendaItem:

    submitter: Submitter
    subject: str
