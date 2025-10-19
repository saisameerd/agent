# Google Ads Helper Agent

This project demonstrates a multi-agent system built using Python and Google's Agent Development Kit (ADK) for Google Ads customer support.

## Project Structure

```
GoogleAdsHelperAgent/
├── __init__.py
├── ads_precheck_agent.py
├── ads_specialist_agent.py
├── main_orchestrator_agent.py
├── requirements.txt
└── instruction files/
    ├── ads_precheck_instruction.txt
    ├── ads_specialist_instruction.txt
    └── google_ads_helper_instruction.txt
```

## Agents Overview

### 1. AdsPreCheck Agent
- **Purpose**: First point of contact for Google Ads helpline
- **Function**: Greets users and determines if they need Google Ads assistance
- **Routing**: Routes to Ads Specialist or ends conversation based on user intent

### 2. Ads Specialist Agent  
- **Purpose**: Introduces as Ads Specialist and enforces details collection
- **Function**: Prevents product/service discussions until customer details are collected
- **Enforcement**: Strictly enforces collection of name, company, website, and reason for calling

### 3. Main Orchestrator Agent
- **Purpose**: Coordinates the entire Google Ads support workflow
- **Function**: Manages handoffs between sub-agents and maintains conversation context

## Usage

```python
from GoogleAdsHelperAgent import root_agent

# Use the root agent in your ADK runner
```

## Features

- **Intelligent Routing**: Automatically routes users based on their needs
- **Strict Enforcement**: Ensures customer details are collected before business discussions
- **Professional Communication**: Maintains Google's brand voice throughout
- **State Management**: Preserves context across agent transitions
- **Modular Design**: Each agent handles a specific task (following Dialogflow playbook pattern)
