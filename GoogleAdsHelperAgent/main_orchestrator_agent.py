# Google Ads Helper Agent - Main Orchestrator
# This file contains the main agent structure for the Google Ads helpline

from google.adk.agents import LlmAgent, LoopAgent
from google.adk.tools import agent_tool

# Import the agents
from .ads_precheck_agent import ads_precheck_agent
from .ads_specialist_agent import ads_specialist_agent

# --- Main Google Ads Helper Agent ---
# This agent orchestrates the entire Google Ads support flow
google_ads_helper_agent = LlmAgent(
    name="GoogleAdsHelperAgent",
    model="gemini-2.0-flash-001",
    instruction="google_ads_helper_instruction.txt",
    description="Main orchestrator for Google Ads helpline that routes users to appropriate specialists based on their needs.",
    tools=[
        agent_tool.AgentTool(agent=ads_precheck_agent),
        agent_tool.AgentTool(agent=ads_specialist_agent)
    ],
    output_key="helper_agent_result"
)

# Alternative: Loop Agent approach for sequential workflow
# Uncomment this if you prefer a LoopAgent structure instead
"""
google_ads_helper_agent = LoopAgent(
    name="GoogleAdsHelperAgent",
    sub_agents=[ads_precheck_agent, ads_specialist_agent],
    max_iterations=5
)
"""

# Root agent for the runner
root_agent = google_ads_helper_agent
