"""
Votes are closed in three ways:
1. Quorum is reached on the vote, and 72 hours have passed
2. Quorum is reached, and co-chairs close the vote
3. All members vote, and 24 hours pass
"""


def reached_quorum(vote) -> bool:
    pass


def close_vote(days=3, num_voters=11, quorum=None):
    if quorum is None:
        quorum = num_voters

    # if post is days old and has reached quorum, close
