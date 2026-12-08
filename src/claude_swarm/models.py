"""Pinned Claude model IDs used across the swarm.

Opus plans and reviews; Haiku runs the parallel worker agents.
Change these in one place to move the whole swarm to a new model.
"""

PLANNER_MODEL = "claude-opus-5-5"  # task decomposition + quality gate
WORKER_MODEL = "claude-haiku-5-5"  # parallel worker agents

