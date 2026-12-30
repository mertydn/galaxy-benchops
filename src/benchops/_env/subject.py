"""The agent under test: where its checkout is.

A run evaluates a specific commit of an agent. The checkout is named once, here, so nothing else in
this repository has to know where it lives or how it is built.
"""

import functools
import os
import pathlib

from . import description

ENV = "OLIT_ROOT"

# What marks a checkout of the agent: the directories its loop lives in.
SOURCE = {"olit": ("core/src/agent", "olit/src/agent")}

# The agent as one Node module, speaking JSON lines; built from the checkout, never vendored.
SESSION = {"olit": "dist/session.mjs"}
BUILD = {"olit": "npm run build:session"}


def root(agent="olit"):
    """The checkout under test."""
    value = os.environ.get(ENV)
    if not value:
        raise SystemExit(f"set {ENV} to a checkout of the agent under test")
    path = pathlib.Path(value).expanduser().resolve()
    if not all((path / source).is_dir() for source in SOURCE[agent]):
        raise SystemExit(f"{path} does not look like an {agent} checkout")
    return path


@functools.lru_cache(maxsize=None)
def describe(agent="olit"):
    """What the agent publishes about itself."""
    return description.load(str(root(agent)), agent=agent)
