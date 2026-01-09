from .agent import root_agent

from braintrust_adk import setup_adk

setup_adk(
    project_name="my-adk-project",
)

__all__ = ["root_agent"]

