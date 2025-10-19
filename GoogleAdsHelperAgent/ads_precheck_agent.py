from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

def process_ads_precheck_response(user_response: str) -> dict:
    """
    Processes the user's response to determine the next step in the AdsPreCheck flow.
    
    Args:
        user_response: The user's reply to the initial greeting and routing question.
        
    Returns:
        A dictionary indicating the routing decision and next steps.
    """
    # Normalize the response for better matching
    response_lower = user_response.lower().strip()
    
    # Affirmative responses indicating they want to continue with ads
    affirmative_keywords = [
        "yes", "yeah", "yep", "sure", "okay", "ok", "continue", 
        "proceed", "ads", "google ads", "advertising", "campaign",
        "specialist", "help with ads", "ads help", "advertising help"
    ]
    
    # Negative responses indicating they need something else
    negative_keywords = [
        "no", "nope", "something else", "different", "other", 
        "not ads", "not advertising", "wrong number", "mistake"
    ]
    
    # Check for affirmative responses
    if any(keyword in response_lower for keyword in affirmative_keywords):
        return {
            "status": "route_to_ads_specialist",
            "message": "Great! I'll connect you with an Ads specialist who can help you with your Google Ads needs.",
            "next_action": "default_subagent"
        }
    
    # Check for negative responses
    elif any(keyword in response_lower for keyword in negative_keywords):
        return {
            "status": "inform_and_end",
            "message": "I understand. This line is specifically dedicated to Google Ads services. For other Google services and general support, please visit the Google Help Center at support.google.com or call the main Google support line. Thank you for calling, and have a great day!",
            "next_action": "end_conversation"
        }
    
    # If unclear, ask for clarification
    else:
        return {
            "status": "clarify_intent",
            "message": "I want to make sure I understand correctly. Are you calling about Google Ads services, or do you need help with something else?",
            "next_action": "wait_for_clarification"
        }

# Create the function tool
ads_precheck_routing_tool = FunctionTool(
    function=process_ads_precheck_response,
    name="process_ads_precheck_response",
    description="Processes the user's response to determine if they need Google Ads help or something else, and routes accordingly."
)

# --- AdsPreCheck Agent ---
ads_precheck_agent = LlmAgent(
    name="AdsPreCheckAgent",
    model="gemini-2.0-flash-001",
    instruction="ads_precheck_instruction.txt",
    description="Greets users and determines if they are calling about Google Ads services or need assistance with something else.",
    tools=[ads_precheck_routing_tool],
    output_key="ads_precheck_result"
)
