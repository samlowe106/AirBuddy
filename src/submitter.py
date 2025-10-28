from dataclasses import dataclass


@dataclass
class Submitter:
    """
    A Submitter is someone who makes an AirTable submission and should be notified when the vote closes
    """

    email: str
    discord_handle: str
